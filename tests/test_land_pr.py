"""555: the factory lands through pull requests. Where the base branch's `[git] land` is `"pr"`, a
landing train commits, stacks and gates its batch as it does locally, then proposes each change in
order through `sdlc.py close`'s own pull-request path, waits for GitHub to merge it, and finishes
it with the same close. The remote is a bare repository whose path names github.com, as the GitHub
tracker asks of a remote, and `gh` is `tests/conftest.py`'s fake, which `_merge()` merges in that
repository the way GitHub does, so nothing here leaves the machine. Every `sdlc.py` call and loop
step runs in this process (`tests/in_process.py`)."""

from __future__ import annotations

import importlib.util
import json
import os
import subprocess
from datetime import UTC, datetime, timedelta
from pathlib import Path

import in_process
import intents
import pytest
from factory_helpers import _recorded
from train_driver import _run, asked_about, drive_train, verdict

# A train begun by the person or a batch is refused in an agent's session (688), and a builder
# may run this suite in one: each test here runs as the person unless it sets the marker.
pytestmark = pytest.mark.usefixtures("as_the_person")

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load("sdlc_for_land_pr", ROOT / "scripts" / "sdlc.py")
factory = _load("factory_land_pr", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
board = sdlc._load_board()
REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]
GITHUB = '[archive]\ntarget = "github"\n'
# Landing through pull requests, its register on GitHub's issues as pr-check asks (595).
PR = GITHUB + '[register]\nbackend = "issues"\n[git]\nland = "pr"\n'
INBOX = ".sdlc/work/inbox.md"


@pytest.fixture(autouse=True)
def _in_process(monkeypatch, as_the_person) -> None:
    in_process.in_process(monkeypatch, factory, sdlc)


@pytest.fixture(autouse=True)
def _editor_fails(monkeypatch) -> None:
    """A rebase that lost its own `GIT_EDITOR=true` fails here rather than taking the shell's."""
    monkeypatch.setenv("GIT_EDITOR", "false")


@pytest.fixture
def fake(gh, tmp_path):
    """The fake `gh`, whose state a test reads by calling it and changes by `set`."""

    class Fake:
        def __call__(self) -> dict:
            return {"prs": [], **gh()}

        def set(self, **more) -> None:
            state = {**self(), **more}
            (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")

        def pr(self, number: int, **more) -> None:
            prs = [{**p, **(more if p["number"] == number else {})} for p in self()["prs"]]
            self.set(prs=prs)

        def created(self) -> list[list[str]]:
            return [c for c in self()["calls"] if c[:2] == ["pr", "create"]]

    return Fake()


@pytest.fixture
def remote(tmp_path, monkeypatch) -> Path:
    """The bare repo the fake `gh` reads an open pull request's head from."""
    monkeypatch.setenv("FAKE_GH_REMOTE", str(_bare(tmp_path)))
    return _bare(tmp_path)


def _bare(tmp_path: Path) -> Path:
    return tmp_path / "github.com" / "o" / "r.git"


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    )
    return out.stdout.strip()


def _repo(tmp_path: Path, config: str = PR, check: str | None = "true") -> Path:
    """A host on `main` with `origin` a bare repo holding it, its base branch's config `config`
    and, with `check`, that `[commands] check`."""
    root = tmp_path / "host"
    root.mkdir()
    (root / "README.md").write_text("one\ntwo\nthree\n", encoding="utf-8", newline="\n")
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / INBOX).write_text("# Inbox\n\n> The register.\n", encoding="utf-8", newline="\n")
    if check is not None:
        config += f"[commands]\ncheck = {json.dumps(check)}\n"
    (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    bare = _bare(tmp_path)
    bare.parent.mkdir(parents=True)
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
    _git(root, "remote", "add", "origin", str(bare))
    _git(root, "push", "-q", "-u", "origin", "main")
    return root


def _ready(root: Path, slug: str, edit: dict[str, str] | None = None) -> Path:
    """A change made by `sdlc.py new` at `stage: test`, built (each path in `edit` written, by
    default `<slug>.txt`), with the approver's READY and one build round every reviewer passed, as
    a factory run leaves one. Returns its worktree."""
    assert sdlc.cmd_new(root, slug, 1, None, worktree=True) == 0
    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    folder = _folder(tree)
    intent = intents.write(folder / "intent.md")
    text = intent.read_text(encoding="utf-8").replace("stage: plan", "stage: test")
    intent.write_text(text.replace("stage: design", "stage: test"), encoding="utf-8", newline="\n")
    (folder / "decision.md").write_text(
        "DECISION: READY\n\nIt does what it says.\n\n- IMPACT: minor — a test change\n",
        encoding="utf-8",
        newline="\n",
    )
    for path, content in (edit or {f"{slug}.txt": f"{slug}\n"}).items():
        (tree / path).parent.mkdir(parents=True, exist_ok=True)
        (tree / path).write_text(content, encoding="utf-8", newline="\n")
    (folder / "build").mkdir()
    (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8", newline="\n")
    hashes = factory._tree_hashes(tree, "main")
    factory.snapshot_path(folder, 1).write_text(
        "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8", newline="\n"
    )
    (folder / "reviews" / "round-1").mkdir(parents=True)
    for role in REVIEWED:
        (folder / "reviews" / "round-1" / f"{role}.md").write_text(
            verdict(factory, role), "utf-8", newline="\n"
        )
        _recorded(folder / "reviews" / "round-1" / f"{role}.md")
    return tree


def _folder(tree: Path) -> Path:
    return tree / ".sdlc" / "work" / tree.name


def _teammate(tmp_path: Path, bare: Path, name: str = "theirs") -> Path:
    """Another clone of the remote, whose commits are somebody else's."""
    clone = tmp_path / name
    if not clone.exists():
        _git(tmp_path, "clone", "-q", str(bare), str(clone))
    return clone


def _push_theirs(clone: Path, branch: str, files: dict[str, str], subject: str) -> str:
    """A commit of the teammate's on `branch`, pushed; its sha."""
    _git(clone, "fetch", "-q", "origin")
    _git(clone, "checkout", "-q", "-B", "work", f"origin/{branch}")
    for name, text in files.items():
        (clone / name).parent.mkdir(parents=True, exist_ok=True)
        (clone / name).write_text(text, encoding="utf-8")
    _git(clone, "add", "-A")
    _git(clone, "commit", "-q", "-m", subject)
    _git(clone, "push", "-q", "origin", f"work:{branch}")
    return _git(clone, "rev-parse", "work")


def _merge(tmp_path: Path, bare: Path, fake, branch: str) -> str:
    """Merge `branch`'s pull request into the remote's main as GitHub's rebase merge does, each
    commit made again under its own committer; the commit GitHub names as the merge."""
    clone = tmp_path / "github"
    if not clone.exists():
        _git(tmp_path, "clone", "-q", str(bare), str(clone))
    _git(clone, "fetch", "-q", "origin")
    _git(clone, "checkout", "-q", "-B", "main", "origin/main")
    env = {**os.environ, "GIT_COMMITTER_NAME": "GitHub", "GIT_COMMITTER_EMAIL": "g@example.com",
           "GIT_COMMITTER_DATE": "2027-01-05T09:00:00+00:00"}  # fmt: skip
    head = _git(clone, "rev-parse", f"origin/{branch}")
    for sha in _git(clone, "rev-list", "--reverse", f"main..{head}").splitlines():
        subprocess.run(["git", "-C", str(clone), "cherry-pick", "--allow-empty", sha], check=True,
                       env=env, capture_output=True)  # fmt: skip
    _git(clone, "push", "-q", "origin", "main")
    sha = _git(clone, "rev-parse", "main")
    pr = next(p for p in fake()["prs"] if p["headRefName"] == branch and p["state"] == "OPEN")
    fake.pr(pr["number"], state="MERGED", headRefOid=head, mergeCommit={"oid": sha})
    return sha


def _first_parent(root: Path) -> list[str]:
    return _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()


def _begin(root: Path, capsys, by: str = "person", *idents: str) -> tuple[int, dict]:
    names = list(idents) or [r["change"] for r in factory.parking.ready(root)]
    if by == "person":
        asked_about(factory, root, names)
    return _run(capsys, factory.train.cmd_train, root, begin=names, by=by)


# ---------------------------------------------------------------- R1, R2: pr-check before anything


def _rebase_off(root: Path, fake) -> None:
    fake.set(allows={"rebaseMergeAllowed": False})


def _behind_theirs(root: Path, fake) -> None:
    clone = _teammate(root.parent, _bare(root.parent))
    _push_theirs(clone, "main", {"theirs.txt": "x\n"}, "Theirs")


def _file_register(root: Path, fake) -> None:
    """595: the register back on the file, committed on the base branch and pushed."""
    config = root / ".sdlc" / "config.toml"
    text = config.read_text(encoding="utf-8").replace('backend = "issues"', 'backend = "file"')
    config.write_text(text, encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "Register on the file")
    _git(root, "push", "-q", "origin", "main")


def _unparsable(root: Path, fake) -> None:
    """679: the base branch's config committed so it won't parse, the checkout's file as it was."""
    config = root / ".sdlc" / "config.toml"
    was = config.read_text(encoding="utf-8")
    config.write_text(was + "[git\n", encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "Break the config")
    config.write_text(was, encoding="utf-8", newline="\n")
    _git(root, "update-index", "--assume-unchanged", ".sdlc/config.toml")


@pytest.mark.parametrize(
    "broken, name",
    [
        (_rebase_off, "rebase merging"),
        (_file_register, "register"),
        (_unparsable, "on main won't parse"),
    ],
)
def test_an_unmet_prerequisite_refuses_before_the_question(
    tmp_path, fake, remote, capsys, broken, name
) -> None:
    """R2: where the base branch says `land = "pr"`, `land-check` and `train --begin` run
    `sdlc.py pr-check` first and refuse while a prerequisite is unmet, naming it and pr-check's way
    on; land-check writes nothing and asks nothing. With every prerequisite met, it gives a batch
    and a question."""
    root = _repo(tmp_path)
    _ready(root, "aa")
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and out["batch"] and out["question"], out
    broken(root, fake)
    before = _git(root, "status", "--porcelain"), _git(root, "for-each-ref")
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 1 and not out.get("question"), out
    assert any(name in r for r in out["refusals"]), out
    assert (_git(root, "status", "--porcelain"), _git(root, "for-each-ref")) == before
    code, out = _begin(root, capsys)
    assert code == 1 and any(name in r for r in out["refusals"]), out
    assert factory.read_train(root) is None


# ---------------------------------------------------------------- 683: begin pulls the base


def _tip(root: Path) -> str:
    return _git(root, "rev-parse", "main")


def _remote_tip(root: Path) -> str:
    return _git(_bare(root.parent), "rev-parse", "main")


def test_a_base_only_behind_is_pulled_and_the_train_begins(tmp_path, fake, remote, capsys) -> None:
    """683 R3, R6: under `land = "pr"`, begin runs `pull-base` before pr-check, so a base only
    behind begins with no refusal, on the remote's tip, no move counted; its JSON's `pull` starts
    with begin's own entry, `change` null, and the pull's line."""
    root = _repo(tmp_path)
    _ready(root, "aa")
    _behind_theirs(root, fake)
    old = _tip(root)
    code, out = _begin(root, capsys)
    assert code == 0 and out["state"] == "begun", out
    assert _tip(root) == _remote_tip(root) != old
    state = factory.read_train(root)
    assert state["base_tip"] == state["expected"] == _remote_tip(root), state
    assert state["moves"] == 0, state
    first = out["pull"][0]
    assert first["change"] is None and first["state"] == "pulled", out
    assert first["line"].split()[0] == "pulled" and first["to"] == _remote_tip(root), first


def test_a_current_base_adds_no_pull_entry(tmp_path, fake, remote, capsys) -> None:
    """683 R6: a `current` pull adds nothing to begin's `pull`."""
    root = _repo(tmp_path)
    _ready(root, "aa")
    code, out = _begin(root, capsys)
    assert code == 0 and not [p for p in out.get("pull") or [] if p["change"] is None], out


def _a_live_train(root: Path, capsys) -> None:
    _ready(root, "aa")
    assert _begin(root, capsys)[0] == 0
    _ready(root, "bb")


@pytest.mark.parametrize("by", ["person", None])
def test_begin_pulls_nothing_while_a_train_is_live_or_by_is_refused(
    tmp_path, fake, remote, capsys, by
) -> None:
    """683 R4: the under-way check and `--by`'s come before the pull: a refused begin leaves the
    local base where it was, the remote moved."""
    root = _repo(tmp_path)
    if by:
        _a_live_train(root, capsys)
    else:
        _ready(root, "aa")
    _behind_theirs(root, fake)
    old = _tip(root)
    names = [r["change"] for r in factory.parking.ready(root)]
    code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by=by)
    assert code == 1 and out["refusals"], out
    assert _tip(root) == old != _remote_tip(root)


def test_a_local_begin_runs_no_pull(tmp_path, capsys, monkeypatch) -> None:
    """683 R5: where the base lands locally, begin runs no `pull-base`."""
    root = _repo(tmp_path, config="")
    _ready(root, "aa")
    calls = _spy(monkeypatch)
    assert _begin(root, capsys)[0] == 0
    assert not [c for c in calls if c[0] == "pull-base"], calls


def _diverged_main(root: Path, fake) -> None:
    _behind_theirs(root, fake)
    _git(root, "commit", "-q", "--allow-empty", "-m", "mine, unpushed")


def _dirty_main(root: Path, fake) -> None:
    _behind_theirs(root, fake)
    (root / "README.md").write_text("edited, uncommitted\n", encoding="utf-8", newline="\n")


@pytest.mark.parametrize(
    "broken, why",
    [(_diverged_main, "have diverged"), (_dirty_main, "uncommitted changes")],
    ids=["diverged", "dirty main"],
)
def test_a_base_the_pull_leaves_is_refused_with_its_why(
    tmp_path, fake, remote, capsys, broken, why
) -> None:
    """683 R7: pr-check's `base branch` line refuses as before, followed by the pull's line and
    its why; the base unmoved and no train state written."""
    root = _repo(tmp_path)
    _ready(root, "aa")
    broken(root, fake)
    old = _tip(root)
    code, out = _begin(root, capsys)
    assert code == 1, out
    (said,) = [r for r in out["refusals"] if "base branch" in r]
    assert why in said and "left" in said, out
    assert out["pull"] and out["pull"][0]["state"] == "left", out
    assert _tip(root) == old and factory.read_train(root) is None


def _pull_base_fails(monkeypatch) -> None:
    real = factory._sdlc

    def broken(args, cwd, **more):
        if list(args)[:1] == ["pull-base"]:
            return 1, None, "boom: couldn't run"
        return real(args, cwd, **more)

    monkeypatch.setattr(factory, "_sdlc", broken)


@pytest.mark.parametrize("behind", [False, True], ids=["current", "behind"])
def test_a_pull_that_cant_run_refuses_nothing_alone(
    tmp_path, fake, remote, capsys, monkeypatch, behind
) -> None:
    """683 R8: `pull-base` failing is a `left` entry with why, and pr-check decides: a current
    base begins, a base still behind refuses."""
    root = _repo(tmp_path)
    _ready(root, "aa")
    if behind:
        _behind_theirs(root, fake)
    _pull_base_fails(monkeypatch)
    code, out = _begin(root, capsys)
    first = out["pull"][0]
    assert first["change"] is None and first["state"] == "left" and "boom" in first["why"], out
    assert code == (1 if behind else 0), out
    assert (factory.read_train(root) is None) is behind


def test_land_check_lets_a_base_only_behind_through(tmp_path, fake, remote, capsys) -> None:
    """683 R10: land-check gives its batch and question on a base only behind, its `shown` saying
    so and that `train --begin` pulls it first, and changes nothing; the begin that follows
    pulls and begins."""
    root = _repo(tmp_path)
    _ready(root, "aa")
    _behind_theirs(root, fake)
    before = _git(root, "status", "--porcelain"), _git(root, "for-each-ref")
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and out["batch"] and out["question"], out
    said = [ln for ln in out["shown"].splitlines() if "train --begin pulls it first" in ln]
    assert len(said) == 1 and "main is behind origin's" in said[0], out["shown"]
    assert (_git(root, "status", "--porcelain"), _git(root, "for-each-ref")) == before
    code, out = _begin(root, capsys)
    assert code == 0 and _tip(root) == _remote_tip(root), out


# ---------------------------------------------------------------- R3, R4: the question


def _entry(name: str, **parts) -> dict:
    base = {"change": name, "checks": [], "cases": {}, "undone": [], "assumed": [], "recover": [],
            "signals": []}  # fmt: skip
    return {**base, **parts}


def test_the_question_says_each_change_is_proposed(tmp_path, fake, remote, capsys) -> None:
    """R3: in this mode the question and its short form say the batch is proposed, one pull request
    at a time in order, each finished as GitHub merges it, never merged by the plugin and the base
    never pushed; neither says `pushed as git.push says`. R4: without it, both are today's."""
    batch = [_entry("001-a"), _entry("002-b")]
    local = factory.landing.land_question(batch, "main", 4)
    assert local.endswith("and closed in order, pushed as git.push says? "
                          "(yes / yes, with a change / leave one out / no)")  # fmt: skip
    assert factory.landing.land_question(batch, "main", 4, pr=False) == local
    asked = factory.landing.land_question(batch, "main", 4, pr=True)
    assert asked.startswith("Propose 2 changes in this order, 001-a, 002-b, ")
    assert local.split("brought up to date")[0].split(", 001-a, 002-b, ")[1] in asked
    for words in (
        "proposed one at a time in this order, each through its own pull request into main",
        "which GitHub merges by rebase once its rules pass",
        "the next proposed only once the one before has merged and been finished",
        "main fast-forwarded to the remote's, archived, its worktree and branch removed",
        "the plugin never merges a pull request, and main is never pushed",
    ):
        assert words in asked, (words, asked)
    assert "git.push" not in asked
    opening, eye = factory.landing.land_short(batch, "main", pr=True)
    assert opening.startswith("Yes proposes 2 changes in this order, 001-a, 002-b: ")
    assert "one pull request at a time" in opening and "git.push" not in opening
    assert factory.landing.land_short(batch, "main") == factory.landing.land_short(
        batch, "main", pr=False
    )
    root = _repo(tmp_path)
    _ready(root, "aa")
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and out["details"].startswith("Propose 1 change in this order"), out
    assert "one pull request at a time" in out["question"], out


# ---------------------------------------------------------------- R18, R19: a member proposed


def _mark_proposed(root: Path, name: str, number: int = 7) -> None:
    """The train state with change `name` recorded proposed as pull request `number`."""
    path = factory.train.train_path(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    url = f"https://github.com/o/r/pull/{number}"
    state["changes"][name]["proposed"] = {"number": number, "url": url}
    path.write_text(json.dumps(state), encoding="utf-8", newline="\n")


def test_status_and_the_board_show_a_change_waiting_on_its_pull_request(
    tmp_path, fake, remote, capsys
) -> None:
    """R19: `status`'s Train section and the board's card say a proposed member is `waiting on
    #<number>`, from the train's state alone: no `KeyError`, and nothing more read from GitHub.
    R18: `member_state()` gives it `proposed`, which no build may start in."""
    root = _repo(tmp_path)
    tree = _ready(root, "aa")
    _ready(root, "bb")
    assert _begin(root, capsys)[0] == 0
    factory._record_land(tree, _folder(tree), "close")
    _mark_proposed(root, tree.name)
    state = factory.read_train(root)
    assert factory.run_records.member_state(state, tree.name) == "proposed"
    assert "proposed" not in factory.run_records.MEMBER_LIFECYCLE["builds"]
    calls = len(fake()["calls"])
    lines = sdlc._train_lines(sdlc.train_of(root))
    assert f"    1. {tree.name}  waiting on #7" in lines, lines
    assert lines[-1] == "    no loop runs it: /sdlc-factory:land 001", "the one it waits on"
    card = next(c for c in board.state(root)["changes"] if c["change"] == tree.name)
    assert (card["progress"] or {}).get("wait") == "waiting on #7", card
    assert card["next"].startswith("waiting on #7"), card
    assert not [c for c in fake()["calls"][calls:] if c[:2] == ["pr", "view"]]


# ---------------------------------------------------------------- R5–R9, R12: proposing, finishing


def _to(root: Path, capsys, *steps: str, **more) -> dict:
    """Drive the train as the land skill does until its reading names one of `steps` (by default
    `close` or `wait`), `done`, or a stop; that reading."""
    steps = steps or ("close", "wait")
    return drive_train(factory, root, capsys, until=lambda o: o.get("next") in steps, **more)[-1]


def _close(reading: dict, capsys) -> tuple[int, dict]:
    """`land <NNN> --close` for the change a reading names, from its worktree."""
    tree, num = Path(reading["worktree"]), reading["change"].split("-")[0]
    return _run(capsys, factory.landing.cmd_land_close, tree, num)


def _spy(monkeypatch) -> list[list[str]]:
    """Every `sdlc.py` command the factory runs from here on, as its argv."""
    calls, real = [], factory._sdlc

    def spied(args, cwd, **more):
        calls.append(list(args))
        return real(args, cwd, **more)

    monkeypatch.setattr(factory, "_sdlc", spied)
    return calls


def _open_prs(fake) -> list[dict]:
    return [p for p in fake()["prs"] if p["state"] == "OPEN"]


def test_a_train_proposes_one_change_at_a_time(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R6: `land --close` reads `close <NNN> --check` first and proposes through `close <NNN>`,
    `--approved` given its `approves` only when it asks; in a train of two, one pull request after
    the first close, the second opened only once the first merged and was finished. R10: a proposed
    change makes the reading name `wait`, with its pull request."""
    root = _repo(tmp_path)
    a, b = _ready(root, "aa"), _ready(root, "bb")
    assert _begin(root, capsys)[0] == 0
    reading = _to(root, capsys)
    assert (reading["next"], reading["change"]) == ("close", a.name), reading
    calls = _spy(monkeypatch)
    code, out = _close(reading, capsys)
    assert code == 0 and out["state"] == "proposed", out
    checked = [c for c in calls if c[0] == "close"]
    assert checked[0] == ["close", "001", "--check"], calls
    assert checked[-1][:2] == ["close", "001"] and "--check" not in checked[-1]
    assert checked[-1][2:] in ([], ["--approved", checked[-1][-1]]), checked
    assert len(fake()["prs"]) == 1 and fake()["prs"][0]["headRefName"] == a.name
    reading = _to(root, capsys)
    assert (reading["next"], reading["change"]) == ("wait", a.name), reading
    assert reading["pr"]["number"] == fake()["prs"][0]["number"], reading
    code, out = _close(reading, capsys)
    assert code == 0 and out["state"] == "waiting" and len(fake()["prs"]) == 1, out
    _merge(tmp_path, remote, fake, a.name)
    code, out = _close(reading, capsys)
    assert code == 0 and out["state"] == "merged", out
    assert not a.exists() and f"Close {a.name}" in _first_parent(root)
    assert len(fake()["prs"]) == 1, "the second only once the first is finished"
    reading = _to(root, capsys)
    assert (reading["next"], reading["change"]) == ("close", b.name), reading
    code, out = _close(reading, capsys)
    assert code == 0 and out["state"] == "proposed", out
    assert [p["headRefName"] for p in _open_prs(fake)] == [b.name]


def _land_all(root: Path, tmp_path: Path, remote: Path, fake, capsys) -> dict:
    """The train driven to its end as the land skill and GitHub would: each close or wait taken
    by `land --close`, each pull request merged on GitHub as it waits. The last reading."""
    for _ in range(30):
        reading = _to(root, capsys)
        if reading.get("next") in (None, "done", "stop") or "state" in reading:
            return reading
        if reading["next"] == "wait":
            _merge(tmp_path, remote, fake, reading["change"])
        code, out = _close(reading, capsys)
        assert code == 0, out
    raise AssertionError("the train didn't end")


def test_a_local_train_runs_close_alone(tmp_path, capsys, monkeypatch) -> None:
    """R4: with `land = "local"`, `land --close` runs `sdlc.py close <NNN>` alone: no `--check`
    and no `pr-check`, and the train lands as it always has."""
    root = _repo(tmp_path, config="")
    _ready(root, "aa"), _ready(root, "bb")
    assert _begin(root, capsys)[0] == 0
    calls = _spy(monkeypatch)
    reading = drive_train(factory, root, capsys, strict=True)[-1]
    assert reading["next"] == "done" and len(reading["landed"]) == 2, reading
    asked = [c for c in calls if c[0] in ("close", "pr-check")]
    assert asked == [["close", "001"], ["close", "002"]], asked


def test_another_deploy_than_the_yes_stops_before_the_proposal(
    tmp_path, fake, remote, capsys
) -> None:
    """R7: once the base names a deploy the landing's yes didn't, `land --close` proposes nothing:
    the train stops with both commands named and `/sdlc:close <NNN>` the way on."""
    root = _repo(tmp_path)
    _ready(root, "aa")
    assert _begin(root, capsys)[0] == 0
    _to(root, capsys)
    config = PR + '[commands]\ncheck = "true"\nland_deploy = "echo deploy {id}"\n'
    _push_theirs(_teammate(tmp_path, remote), "main", {".sdlc/config.toml": config}, "Deploy")
    _git(root, "pull", "-q", "--ff-only", "origin", "main")
    for _ in range(3):  # the move is followed first: stacked and gated again
        reading = _to(root, capsys)
        code, out = _close(reading, capsys)
        if out.get("state") != "moved":
            break
    assert code == 1 and not fake()["prs"], out
    why = out["refusals"][0]
    assert "deploy echo deploy 001" in why and "no deploy or cleanup" in why, why
    assert "/sdlc:close 001" in why, why


def test_a_remote_base_that_moved_stops_the_proposal(tmp_path, fake, remote, capsys) -> None:
    """R8: a teammate's commit on the remote's base after the gate: `land --close` runs pr-check
    first and proposes nothing, its way on `git pull --ff-only`. After the pull, the new tip is a
    move: the change is gated again before its pull request is opened."""
    root = _repo(tmp_path)
    _ready(root, "aa")
    assert _begin(root, capsys)[0] == 0
    reading = _to(root, capsys)
    assert len(factory.read_train(root)["gates"]) == 1
    _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")
    code, out = _close(reading, capsys)
    assert code == 1 and not fake()["prs"], out
    assert "git pull --ff-only" in out["refusals"][0], out
    _git(root, "pull", "-q", "--ff-only", "origin", "main")
    for _ in range(3):
        reading = _to(root, capsys)
        code, out = _close(reading, capsys)
        if out.get("state") != "moved":
            break
    assert code == 0 and out["state"] == "proposed", out
    state = factory.read_train(root)
    assert state["moves"] == 1 and len(state["gates"]) == 2, state["gates"]


def test_a_proposed_change_is_never_written_to(tmp_path, fake, remote, capsys) -> None:
    """R9: once proposed, no step writes in the change's worktree or moves its branch: its status
    is clean and its HEAD the same across three reruns while it waits, and its finish succeeds."""
    root = _repo(tmp_path)
    a = _ready(root, "aa")
    _ready(root, "bb")
    assert _begin(root, capsys)[0] == 0
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "proposed", out
    head = _git(a, "rev-parse", "HEAD")
    for _ in range(3):
        reading = _to(root, capsys)
        assert reading["next"] == "wait", reading
        code, out = _close(reading, capsys)
        assert code == 0 and out["state"] == "waiting", out
        assert _git(a, "status", "--porcelain") == "" and _git(a, "rev-parse", "HEAD") == head
    _merge(tmp_path, remote, fake, a.name)
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "merged" and not a.exists(), out


@pytest.mark.parametrize("by", ["person", "auto", "autopilot"])
def test_a_merged_change_is_finished_with_its_own_landed_line(
    tmp_path, fake, remote, capsys, monkeypatch, by
) -> None:
    """R12: once GitHub has merged it, close finishes it and the train records it landed at its
    merged `Close`; the base's line holds its commit with the `Sdlc-Landed: by=` its landing wrote,
    and the base's tree no change folder."""
    if by == "autopilot":
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    root = _repo(tmp_path)
    a, b = _ready(root, "aa"), _ready(root, "bb")
    assert _begin(root, capsys, by)[0] == 0
    reading = _land_all(root, tmp_path, remote, fake, capsys)
    assert reading.get("next") == "done" and reading["landed"] == [a.name, b.name], reading
    lines = _first_parent(root)
    assert lines[0] == f"Close {b.name}" and lines[2] == f"Close {a.name}", lines
    for sha in _git(root, "rev-list", "--first-parent", "-n", "4", "main").splitlines():
        body = _git(root, "show", "-s", "--format=%B", sha)
        if not body.startswith("Close "):
            assert f"Sdlc-Landed: by={by}" in body, body
    assert _git(root, "ls-tree", "--name-only", "main:.sdlc/work") == "inbox.md"
    assert _git(root, "rev-parse", "main") == _git(remote, "rev-parse", "main")


def test_a_bug_close_couldn_t_read_is_named_proposed_and_finished(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """780 (2026-12-31-38): a fixed bug close recorded as `unknown` as it proposed the change is
    named by `land --close` as it proposes it, and again by the later run that finishes it, whose
    own close reads no bug at all."""
    root = _repo(tmp_path)
    _ready(root, "aa")
    assert _begin(root, capsys, "person")[0] == 0
    unknown = {"ids": ["2026-12-31-9"], "why": "GitHub holds no entry for it"}
    real = factory._sdlc

    def noting(args, cwd, **more):
        code, out, said = real(args, cwd, **more)
        if args[0] == "close" and "--check" not in args and (out or {}).get("state") == "proposed":
            out = {**out, "fixes_unknown": unknown}
        return code, out, said

    monkeypatch.setattr(factory, "_sdlc", noting)
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "proposed", out
    assert out.get("fixes_unknown") == unknown, out
    monkeypatch.setattr(factory, "_sdlc", real)
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "waiting" and "fixes_unknown" not in out, out
    _merge(tmp_path, remote, fake, "001-aa")
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "merged", out
    assert out.get("fixes_unknown") == unknown, out


HELD = (
    "## [2026-12-01-1] [nit] Held to close\n\nA nit held to close.\n\nTheme: docs\n"
    "Paths: docs/a.md\nCost: S\nValue: low\nRaised by: 000-earlier (correctness)\n"
)


def _merged_stopped(tmp_path, fake, remote, capsys, monkeypatch) -> tuple[Path, Path]:
    """A train of 001-aa, holding a nit, and 002-bb: 001-aa proposed, merged by GitHub, and its
    finish stopped at its register step, recorded landed. The repo and 001-aa's worktree."""
    root = _repo(tmp_path)
    a = _ready(root, "aa", {"aa.txt": "aa\n", ".sdlc/work/001-aa/entries.md": f"# E\n\n{HELD}"})
    _ready(root, "bb")
    assert _begin(root, capsys)[0] == 0
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "proposed", out
    reading = _to(root, capsys)
    assert reading["next"] == "wait", reading
    _merge(tmp_path, remote, fake, a.name)
    with monkeypatch.context() as m:
        m.setattr(sdlc.land_change, "_step_register", lambda c: "GitHub said no")
        code, out = _close(reading, capsys)
    assert code == 1 and out["refusals"][0].startswith(f"{a.name} has landed on main"), out
    assert "GitHub said no" in out["refusals"][0] and a.is_dir(), out
    assert factory.read_train(root)["changes"][a.name]["landed"], "recorded landed"
    return root, a


def test_an_old_state_s_landed_unfinished_change_is_finished(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """792 R7: the train's state gains no key, so one written before 792, its landed member still
    holding the note 780 kept there, reads as `finish`, is finished, and the finish names it."""
    root, a = _merged_stopped(tmp_path, fake, remote, capsys, monkeypatch)
    path = factory.train.train_path(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    keys = {k for c in state["changes"].values() for k in c}
    state["changes"][a.name]["fixes_unknown"] = UNREAD_BUG
    path.write_text(json.dumps(state), encoding="utf-8", newline="\n")
    reading = _to(root, capsys, "finish")
    assert (reading["next"], reading["change"]) == ("finish", a.name), reading
    code, out = _close(reading, capsys)
    assert code == 0 and not a.exists() and out.get("fixes_unknown") == UNREAD_BUG, out
    after = factory.read_train(root)
    assert {k for c in after["changes"].values() for k in c} <= keys | {"fixes_unknown"}, after


def test_a_merged_change_whose_finish_stopped_is_finished_before_the_next(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """Bug 2026-12-31-53 (792 R2): GitHub merged 001-aa, and close's finish stopped at its register
    step, the base already moved onto its `Close`. The train records it landed and stops saying
    so; the next reading's `finish` runs close again, which files the held entry, archives the
    issue, removes the worktree, branch and record, pushing nothing; then 002-bb is proposed."""
    root, a = _merged_stopped(tmp_path, fake, remote, capsys, monkeypatch)
    there = _git(remote, "rev-parse", "main")
    reading = _to(root, capsys, "finish")
    assert (reading["next"], reading["change"]) == ("finish", a.name), reading
    calls = _spy(monkeypatch)
    code, out = _close(reading, capsys)
    assert code == 0 and out["state"] == "merged", out
    assert [c for c in calls if c[0] == "close"] == [["close", "001", "--check"], ["close", "001"]]
    assert not a.exists() and not _git(root, "branch", "--list", a.name)
    proposals = root / ".git" / "sdlc-proposals.json"
    assert not proposals.exists() or a.name not in json.loads(proposals.read_text("utf-8"))
    issues = [i for i in fake()["issues"] if i["number"] != 1]
    filed = [c for i in issues for c in i.get("comments") or [] if "2026-12-01-1" in c["body"]]
    filed += [i for i in issues if "<!-- sdlc:entry:2026-12-01-1" in (i.get("body") or "")]
    assert len(filed) == 1, issues
    [own] = [i for i in fake()["issues"] if i["number"] == 1]
    assert own["state"] == "CLOSED" and {"name": "stage: shipped"} in own["labels"], own
    assert _git(remote, "rev-parse", "main") == there, "nothing pushed to the base"
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "proposed" and out["change"] == "002-bb", out


UNREAD_BUG = {"ids": ["2026-12-31-9"], "why": "GitHub holds no entry for it"}


def _fixing(root: Path, slug: str) -> Path:
    """`_ready()`, its intent naming on `fixes:` a bug GitHub holds no entry for."""
    tree = _ready(root, slug)
    intent = _folder(tree) / "intent.md"
    text = intent.read_text(encoding="utf-8")
    text = text.replace("origin:", "fixes: [2026-12-31-9]\norigin:", 1)
    intent.write_text(text, encoding="utf-8", newline="\n")
    return tree


def _train_forgets(root: Path, name: str) -> None:
    """The train's own copy of the note gone, as a run killed before it wrote it leaves it."""
    path = factory.train.train_path(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state["changes"][name].pop("fixes_unknown", None)
    path.write_text(json.dumps(state), encoding="utf-8", newline="\n")


def _finished_naming(root: Path, tmp_path, remote, fake, capsys, name: str) -> dict:
    """The proposed change waited on, merged by GitHub and finished: the finishing run's JSON."""
    reading = _to(root, capsys)
    assert reading["next"] == "wait", reading
    _merge(tmp_path, remote, fake, name)
    code, out = _close(reading, capsys)
    assert code == 0 and out["state"] == "merged", out
    return out


def test_a_killed_proposal_s_unread_bug_is_named_by_the_finish(
    tmp_path, fake, remote, capsys
) -> None:
    """2026-12-31-50 (792 R13): close keeps the note with its proposal, so the train's own copy
    lost to a kill before it wrote it, its `--check` and the finish still name the bug."""
    root = _repo(tmp_path)
    a = _fixing(root, "aa")
    assert _begin(root, capsys)[0] == 0
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "proposed" and out["fixes_unknown"] == UNREAD_BUG, out
    _train_forgets(root, a.name)
    tree, num = a, a.name[:3]
    shown = _run(capsys, sdlc.closing.cmd_close, tree, num, True)[1]
    assert shown.get("fixes_unknown") == UNREAD_BUG, shown
    out = _finished_naming(root, tmp_path, remote, fake, capsys, a.name)
    assert out.get("fixes_unknown") == UNREAD_BUG, out


def test_a_proposal_close_exited_on_still_names_its_unread_bug(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """2026-12-31-50 (792 R13): close made and pushed the proposal, then exited non-zero, so the
    train kept nothing; its rerun reuses that `Close`, and the finish names the bug."""
    root = _repo(tmp_path)
    a = _fixing(root, "aa")
    assert _begin(root, capsys)[0] == 0
    reading = _to(root, capsys)
    with monkeypatch.context() as m:
        m.setattr(sdlc.land_change, "_tell_github",
                  lambda c: sdlc.closing._refuse(c, "GitHub went away"))  # fmt: skip
        code, out = _close(reading, capsys)
    assert code == 1 and "GitHub went away" in out["refusals"][0], out
    assert "fixes_unknown" not in factory.read_train(root)["changes"][a.name]
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "proposed", out
    _train_forgets(root, a.name)
    out = _finished_naming(root, tmp_path, remote, fake, capsys, a.name)
    assert out.get("fixes_unknown") == UNREAD_BUG, out


def test_an_old_record_s_unread_bug_is_read_from_its_close_commit(
    tmp_path, fake, remote, capsys
) -> None:
    """792 R14: a proposal recorded before 792 keeps no note, and the train's copy is gone too: the
    finish names the bug its `Close` commit's `Sdlc-Fixes:` line records as unknown, with the
    fixed sentence for why."""
    root = _repo(tmp_path)
    a = _fixing(root, "aa")
    assert _begin(root, capsys)[0] == 0
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "proposed", out
    _train_forgets(root, a.name)
    path = root / ".git" / "sdlc-proposals.json"
    record = json.loads(path.read_text(encoding="utf-8"))
    assert record[a.name].pop("fixes_unknown") == UNREAD_BUG, record
    path.write_text(json.dumps(record), encoding="utf-8", newline="\n")
    out = _finished_naming(root, tmp_path, remote, fake, capsys, a.name)
    assert out.get("fixes_unknown") == {"ids": UNREAD_BUG["ids"],
                                        "why": sdlc.closing.UNKNOWN_FIX_WHY}, out  # fmt: skip


def test_a_local_close_rerun_past_its_commit_names_what_the_commit_recorded(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """792 R14: a local landing, its register on GitHub issues, stops past its `Close` commit,
    which recorded the bug as unknown. GitHub holds the entry by the rerun, yet the rerun names
    what the commit recorded, never a fresh read, with the fixed sentence for why."""
    import test_pull_request as pr

    root = _repo(tmp_path, GITHUB + '[register]\nbackend = "issues"\n')
    tree, branch = pr._shipped(root, fixes="[2026-12-31-9]")
    with monkeypatch.context() as m:
        m.setattr(pr.sdlc.closing, "_step_remove_worktree", lambda c: "the worktree was busy")
        code, out = pr._close(root, "001", capsys, monkeypatch)
    assert code == 1 and out["skipped"][0] == "remove worktree", out
    assert out["fixes_unknown"] == UNREAD_BUG, out
    assert _git(root, "log", "-1", "--format=%s", "main") == f"Close {branch}"
    found = {"id": "2026-12-31-9", "date": "2026-12-31", "fields": {}}
    held = {found["id"]: found}
    monkeypatch.setattr(pr.sdlc.register_github, "entries_of", lambda home, ids: held)
    code, out = pr._close(root, "001", capsys, monkeypatch)
    assert code == 0 and not tree.exists(), out
    assert out.get("fixes_unknown") == {"ids": UNREAD_BUG["ids"],
                                        "why": pr.sdlc.closing.UNKNOWN_FIX_WHY}, out  # fmt: skip


def test_a_proposal_releases_no_hold(tmp_path, fake, remote, capsys) -> None:
    """R21: the holds a landing releases are reported by the run that finishes the change, never
    by the one that proposes it: a change held on one proposed and not merged still waits."""
    root = _repo(tmp_path)
    _ready(root, "aa")
    held = _ready(root, "cc")
    runs = _folder(held) / "runs"
    runs.mkdir(exist_ok=True)
    (runs / "held.md").write_text("HELD: 001\nSINCE: 2026-12-24T14:05:52Z\n", encoding="utf-8")
    assert _begin(root, capsys, "person", "001")[0] == 0
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "proposed" and not out.get("released"), out
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "waiting" and not out.get("released"), out
    _merge(tmp_path, remote, fake, "001-aa")
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and [r["change"] for r in out.get("released", [])] == [held.name], out


def test_nothing_is_proposed_before_the_gate(tmp_path, fake, remote, capsys) -> None:
    """R5: a red tip is bisected and the change at fault ejected before anything is proposed: no
    pull request while the tip is red, and none ever for the ejected change."""
    root = _repo(tmp_path, check="test ! -f bb.txt")
    _ready(root, "aa"), _ready(root, "bb")
    assert _begin(root, capsys)[0] == 0
    seen: list[tuple] = []

    def watch(reading: dict) -> bool:
        seen.append((reading.get("next"), len(fake()["prs"])))
        return reading.get("next") in ("close", "wait")

    reading = drive_train(factory, root, capsys, until=watch)[-1]
    assert reading["next"] == "close" and reading["change"] == "001-aa", reading
    assert ("eject", 0) in seen and all(n == 0 for _, n in seen), seen
    reading = _land_all(root, tmp_path, remote, fake, capsys)
    assert [p["headRefName"] for p in fake()["prs"]] == ["001-aa"], fake()["prs"]


def test_a_repo_that_switches_to_pull_requests_mid_train(tmp_path, fake, remote, capsys) -> None:
    """R17: each change closes the way close decides, by the base's config before it: the change
    that sets `land = "pr"` lands locally, the `commands` signal naming the key at its landing,
    and the next in the same train is proposed."""
    config = GITHUB + '[git]\npush = ["close"]\n'
    root = _repo(tmp_path, config=config)
    turns = PR.replace('[git]\nland = "pr"\n', '[git]\nland = "pr"\npush = ["close"]\n')
    sets = _ready(root, "aa", {".sdlc/config.toml": turns + '[commands]\ncheck = "true"\n'})
    _ready(root, "bb")
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    named = [c["key"] for c in out["batch"][0].get("commands") or []]
    assert "git.land" in named, out["batch"][0]
    assert _begin(root, capsys)[0] == 0
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and "state" not in out and f"Close {sets.name}" in _first_parent(root), out
    assert not fake()["prs"]
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "proposed", out
    assert [p["headRefName"] for p in fake()["prs"]] == ["002-bb"]
    assert factory.read_train(root)["changes"]["002-bb"]["proposed"]["number"], "the train's own"
    assert factory.landing.through_pr(root)


# ---------------------------------------------------------------- R10, R11, R14–R16: waiting


def _clocked(monkeypatch, on_pause=None) -> list[float]:
    """The loop's clock and its sleep stood in for: each pause moves the clock on by its seconds,
    then calls `on_pause(n)`, `n` the pauses so far. The pauses, as they come."""
    now = [datetime(2027, 1, 5, 9, 0, tzinfo=UTC)]
    pauses: list[float] = []

    def pause(seconds: float) -> None:
        pauses.append(seconds)
        now[0] += timedelta(seconds=seconds)
        if on_pause is not None:
            on_pause(len(pauses))

    monkeypatch.setattr(factory, "_clock", lambda: now[0])
    monkeypatch.setattr(factory.train, "_pause", pause)
    return pauses


def _reads(calls: list[list[str]], num: str = "001") -> int:
    return sum(c == ["close", num, "--check"] for c in calls)


def _proposed(root: Path, capsys, *slugs: str) -> list[Path]:
    """A train over `slugs`, begun by the person, its first change proposed."""
    trees = [_ready(root, s) for s in slugs]
    assert _begin(root, capsys)[0] == 0
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "proposed", out
    return trees


def _run_train(root: Path, capsys) -> tuple[int, dict]:
    return _run(capsys, factory.train.cmd_train, root, run=True)


def _on_remote(bare: Path, branch: str) -> str:
    return _git(bare, "rev-parse", f"refs/heads/{branch}")


def test_the_loop_waits_then_stops_at_wait(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R10: the loop reads a proposed change's pull request once each `MERGE_EVERY`, through
    close's `--check`, and stops at `wait`, exit 0, naming it, once `MERGE_WAIT` has passed; a
    cancel is read between reads; a train begun by autopilot ends after one read; a merge seen
    mid-wait is finished and the train ends."""
    root = _repo(tmp_path)
    (a,) = _proposed(root, capsys, "aa")
    number = fake()["prs"][0]["number"]
    monkeypatch.setattr(factory.train, "MERGE_WAIT", 180)
    calls = _spy(monkeypatch)
    pauses = _clocked(monkeypatch)
    code, out = _run_train(root, capsys)
    stopped = out["stopped"]
    assert code == 0 and stopped["next"] == "wait" and stopped["change"] == a.name, out
    assert stopped["pr"]["number"] == number and f"#{number}" in stopped["reason"], stopped
    assert pauses == [60, 60, 60] and _reads(calls) == 4, (pauses, calls)
    assert [(p["change"], p["number"]) for p in out["proposed"]] == [(a.name, number)], out
    assert not _git(a, "status", "--porcelain"), "nothing recorded in its worktree"

    cancel = factory._slot_dir(root) / factory.train.TRAIN_CANCEL
    calls.clear()
    pauses = _clocked(monkeypatch, lambda n: cancel.write_text("", encoding="utf-8"))
    code, out = _run_train(root, capsys)
    assert code == 1 and out["stopped"]["next"] == "cancel", out
    assert pauses == [60] and _reads(calls) == 1, (pauses, calls)

    state = factory.read_train(root)
    factory.train.write_train(root, {**state, "by": "autopilot"})
    calls.clear()
    pauses = _clocked(monkeypatch)
    code, out = _run_train(root, capsys)
    assert code == 0 and out["stopped"]["next"] == "wait" and not pauses, out
    assert _reads(calls) == 1, calls
    factory.train.write_train(root, state)

    pauses = _clocked(monkeypatch, lambda n: n == 2 and _merge(tmp_path, remote, fake, a.name))
    code, out = _run_train(root, capsys)
    assert code == 0 and out.get("done") and len(pauses) == 2, out
    assert f"Close {a.name}" in _first_parent(root) and factory.read_train(root) is None


def test_a_stale_proposal_is_never_pushed_again(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R11: once a teammate's merge moves the remote's base, close calls the proposal stale and
    the train keeps waiting, its branch on the remote never pushed again; the `wait` stop says
    `/sdlc:close <NNN>` brings it up to date."""
    root = _repo(tmp_path)
    (a,) = _proposed(root, capsys, "aa")
    pushed = _on_remote(remote, a.name)
    _behind_theirs(root, fake)
    for _ in range(2):
        code, out = _close(_to(root, capsys), capsys)
        assert code == 0 and out["state"] == "waiting" and out["stale"], out
        assert _on_remote(remote, a.name) == pushed
    monkeypatch.setattr(factory.train, "MERGE_WAIT", 0)
    _clocked(monkeypatch)
    code, out = _run_train(root, capsys)
    assert code == 0 and out["stopped"]["next"] == "wait", out
    assert "/sdlc:close 001 brings it up to date" in out["stopped"]["way_on"], out
    assert _on_remote(remote, a.name) == pushed and len(fake.created()) == 1


def test_a_closed_pull_request_stops_the_train(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R14: a pull request closed unmerged stops the train with close's two ways on, nothing put
    back: the change is still proposed, the next still stacked."""
    root = _repo(tmp_path)
    a, b = _proposed(root, capsys, "aa", "bb")
    heads = {t.name: _git(t, "rev-parse", "HEAD") for t in (a, b)}
    stacked = factory.read_train(root)["changes"][b.name]["stacked"]
    fake.pr(fake()["prs"][0]["number"], state="CLOSED")
    _clocked(monkeypatch)
    code, out = _run_train(root, capsys)
    stopped = out["stopped"]
    assert code == 1 and stopped["next"] == "wait" and stopped["change"] == a.name, stopped
    assert "/sdlc:drop 001" in stopped["way_on"] and "reopen" in stopped["way_on"], stopped
    state = factory.read_train(root)
    member = factory.run_records.member_state
    assert member(state, a.name) == "proposed" and state["changes"][b.name]["stacked"] == stacked
    assert {t.name: _git(t, "rev-parse", "HEAD") for t in (a, b)} == heads
    assert not _git(a, "status", "--porcelain"), "nothing written in the proposed change"


def test_stop_leaves_a_proposed_change_proposed(tmp_path, fake, remote, capsys) -> None:
    """R15: `--eject` refuses a proposed change; `--stop` leaves it as it is, out of the train,
    naming `/sdlc:close <NNN>`, and puts the rest back: its remote branch, close's record and its
    worktree untouched."""
    root = _repo(tmp_path)
    a, b = _proposed(root, capsys, "aa", "bb")
    number = fake()["prs"][0]["number"]
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    record = (common / sdlc.PROPOSALS).read_bytes()
    head, pushed = _git(a, "rev-parse", "HEAD"), _on_remote(remote, a.name)
    code, out = _run(capsys, factory.train.cmd_train, root, eject="001")
    assert code == 1 and "train --stop leaves it as it is" in out["refusals"][0], out
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and out["left_proposed"] == [
        {"change": a.name, "number": number, "way_on": "/sdlc:close 001"}
    ], out
    assert [p["change"] for p in out["put_back"]] == [b.name], out
    assert factory.read_train(root) is None
    assert (common / sdlc.PROPOSALS).read_bytes() == record
    assert _git(a, "rev-parse", "HEAD") == head and _on_remote(remote, a.name) == pushed
    assert not _git(a, "status", "--porcelain")
    on_a = subprocess.run(["git", "-C", str(b), "merge-base", "--is-ancestor", head, "HEAD"],
                          capture_output=True)  # fmt: skip
    assert on_a.returncode == 1, "the other is back off the stack"


def _kill_after_close(monkeypatch) -> None:
    """Killed once close has pushed and opened its pull request, before the train writes it."""
    real, done = factory._sdlc, []

    def killed(args, cwd, **more):
        said = real(args, cwd, **more)
        if args[0] == "close" and "--check" not in args and not done:
            done.append(args)
            raise KeyboardInterrupt("killed")
        return said

    monkeypatch.setattr(factory, "_sdlc", killed)


def _kill_before_close_records(monkeypatch) -> None:
    """Killed once GitHub opened the pull request, before close records its number."""
    real, done = sdlc.closing._save, []

    def killed(c, **more):
        if "number" in more and not done:
            done.append(more)
            raise KeyboardInterrupt("killed")
        return real(c, **more)

    monkeypatch.setattr(sdlc.closing, "_save", killed)


def _kill_in_the_finish(monkeypatch) -> None:
    """Killed inside close's finish, once the base has the merged commits, before its archive."""
    real, done = sdlc.closing._step_archive, []

    def killed(c):
        if not done:
            done.append(c)
            raise KeyboardInterrupt("killed")
        return real(c)

    monkeypatch.setattr(sdlc.closing, "_step_archive", killed)


@pytest.mark.parametrize(
    "kill", [_kill_after_close, _kill_before_close_records, _kill_in_the_finish]
)
def test_a_killed_train_proposes_once(tmp_path, fake, remote, capsys, monkeypatch, kill) -> None:
    """R16: a train killed while it proposes, waits or finishes resumes from its records: one pull
    request created, one `Close` on the base."""
    root = _repo(tmp_path)
    a = _ready(root, "aa")
    assert _begin(root, capsys)[0] == 0
    if kill is _kill_in_the_finish:
        code, out = _close(_to(root, capsys), capsys)
        assert code == 0 and out["state"] == "proposed", out
        _merge(tmp_path, remote, fake, a.name)
    kill(monkeypatch)
    with pytest.raises(KeyboardInterrupt):
        _close(_to(root, capsys), capsys)
    capsys.readouterr()
    pushed = _on_remote(remote, a.name)  # close pushed before every kill point
    for _ in range(4):  # each kill is once: the rerun is the train's own
        reading = _to(root, capsys)
        if reading.get("next") in (None, "done", "stop"):
            break
        if reading["next"] == "wait" and _open_prs(fake):
            _merge(tmp_path, remote, fake, a.name)
        code, out = _close(reading, capsys)
        assert code == 0, out
    assert reading.get("next") == "done", reading
    assert len(fake.created()) == 1, fake.created()
    assert fake()["prs"][0]["headRefOid"] == pushed, "the commit pushed before the kill, alone"
    assert _first_parent(root).count(f"Close {a.name}") == 1


@pytest.mark.parametrize("why", ["unfinished", "moved"])
def test_a_resumed_stale_proposal_goes_on_only_for_close_s_own_push(
    tmp_path, fake, remote, capsys, monkeypatch, why
) -> None:
    """588 (nit 2026-12-25-26): a train resuming a proposal that `close --check` calls `stale` goes
    on to `close` only when `--check` says the stale is close's own unfinished push or pull request
    (`unfinished`); a stale for any other reason, read here as `--check` without that key, stops the
    train naming `/sdlc:close NNN`, runs no close and writes nothing in the worktree."""
    root = _repo(tmp_path)
    a = _ready(root, "aa")
    assert _begin(root, capsys)[0] == 0
    _kill_before_close_records(monkeypatch)
    with pytest.raises(KeyboardInterrupt):
        _close(_to(root, capsys), capsys)
    capsys.readouterr()
    real = factory.landing._close_check

    def checked(main, num):
        code, shown, said = real(main, num)
        assert (shown["state"], shown.get("unfinished")) == ("stale", True), shown
        if why == "moved":
            shown.pop("unfinished")
        return code, shown, said

    monkeypatch.setattr(factory.landing, "_close_check", checked)
    calls = _spy(monkeypatch)
    before = _git(a, "status", "--porcelain"), _git(root, "rev-parse", a.name)
    code, out = _close(_to(root, capsys), capsys)
    ran = [c for c in calls if c[0] == "close" and "--check" not in c]
    if why == "unfinished":
        assert code == 0 and out["state"] == "proposed" and len(ran) == 1, out
        assert len(fake.created()) == 1, fake.created()
        return
    assert code == 1 and not ran, (out, calls)
    assert "/sdlc:close 001" in out["refusals"][0] + out["way_on"], out
    assert "stale" in out["refusals"][0], out
    after = _git(a, "status", "--porcelain"), _git(root, "rev-parse", a.name)
    assert after == before
    assert factory.read_train(root)["changes"][a.name].get("proposing"), "still close's to finish"


# ---------------------------------------------------------------- R13: a merge onto a moved base


def test_a_merge_onto_a_moved_base_gates_the_next_again(tmp_path, fake, remote, capsys) -> None:
    """R13: a teammate's merge lands before the first change merges, so GitHub merges it onto a
    base the train didn't expect: the move counts against `[land] moves`, and the second change is
    stacked and gated again before its pull request opens."""
    root = _repo(tmp_path)
    a, b = _proposed(root, capsys, "aa", "bb")
    gates = len(factory.read_train(root)["gates"])
    _behind_theirs(root, fake)
    _merge(tmp_path, remote, fake, a.name)
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "merged", out
    state = factory.read_train(root)
    assert state["moves"] == 1 and not state["changes"][b.name].get("stacked"), state
    seen: list[tuple] = []

    def watch(reading: dict) -> bool:
        now = factory.read_train(root)
        seen.append((reading.get("next"), len(now["gates"]) if now else None, len(fake()["prs"])))
        return reading.get("next") in ("close", "wait", "stop")

    reading = drive_train(factory, root, capsys, until=watch)[-1]
    assert (reading["next"], reading["change"]) == ("close", b.name), (reading, seen)
    assert ("stack", gates, 1) in seen and seen[-1][1] > gates, seen
    code, out = _close(reading, capsys)
    assert code == 0 and out["state"] == "proposed", out
    assert "theirs.txt" in _git(b, "ls-tree", "-r", "--name-only", "HEAD"), "on the moved base"


# ---------------------------------------------------------------- R20: autopilot


def test_autopilot_builds_on_while_a_proposal_waits(tmp_path, monkeypatch) -> None:
    """R20: a train stopped at `wait` is no stop to autopilot: no `train --stop`, the change
    placed `proposed` with its pull request; the run builds on, reads the train again at most
    once in `MERGE_EVERY` and begins no other train meanwhile; its summary names the pull request
    and `/sdlc-factory:land`; and its question says it proposes the rest."""
    ap = factory.autopilot
    a, b, c = "001-aa", "002-bb", "003-cc"
    where = str(tmp_path)
    state = {
        "id": "r1", "started": ap._stamp(), "bounds": {}, "planned_out": "the plan is spent",
        "changes": {a: {"place": "ready", "worktree": where},
                    b: {"place": "building", "worktree": where},
                    c: {"place": "ready", "worktree": where}},
        "config": {**ap.CONFIG, "parallel": 2, "land_batch": 1,
                   "debt_weights": dict(ap.DEBT_WEIGHTS), "risk_weights": dict(ap.RISK_WEIGHTS)},
    }  # fmt: skip
    for name, stand_in in (("spent", []), ("hard_stops", []), ("pushed", False), ("run_usd", 0)):
        monkeypatch.setattr(ap, name, lambda *_, v=stand_in: v)
    monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
    pr = {"change": a, "number": 7, "url": "https://github.com/o/r/pull/7"}
    waiting = {"next": "wait", "change": a, "waiting": True, "reason": "#7 waits", "way_on": "x"}
    outs = {"land-check": {"batch": [{"change": a}]},
            "train": {"landed": [], "proposed": [pr], "stopped": waiting}}  # fmt: skip
    ran: list[list[str]] = []

    def step(main, argv, cwd):
        ran.append(list(argv))
        out = {"state": "begun"} if argv[:2] == ["train", "--begin"] else outs.get(argv[0], {})
        return {"argv": list(argv), "code": 0, "out": out, "said": ""}

    monkeypatch.setattr(ap, "run_step", step)
    got = ap.land_batch(tmp_path, state, [a])
    assert ["train", "--stop"] not in ran and not got["held"], (ran, got)
    assert got["proposed"] == {a: {"number": 7, "url": pr["url"]}}, got
    ap.apply_landing(tmp_path, state, got)
    assert state["changes"][a]["place"] == "proposed" and state["changes"][a]["pr"]["number"] == 7
    keys = [k for k, _ in ap.starts(tmp_path, state, {}, [])]
    assert b in keys and "train" not in keys, keys

    data = ap.summary(tmp_path, state)
    assert data["proposed"] == {a: {"number": 7, "url": pr["url"]}} and a not in data["in_flight"]
    text = ap.write_summary(tmp_path, state).read_text(encoding="utf-8")
    said = f"- {a}: waits on #7 ({pr['url']}); once GitHub merges it, /sdlc-factory:land 001"
    assert said in text, text

    later = ap._now() + timedelta(seconds=factory.train.MERGE_EVERY)
    monkeypatch.setattr(ap, "_now", lambda: later)
    found = dict(ap.starts(tmp_path, state, {}, []))
    ran.clear()
    outs["train"] = {"landed": [a], "proposed": []}
    got = found["train"]()
    assert ran == [["train", "--run"]], "read again, never a new train for 003"
    ap.apply_landing(tmp_path, state, got)
    assert state["changes"][a]["place"] == "landed" and state.get("train_read") is None

    goal = {"arg": "G1", "title": "t", "source": "direction"}
    bounds, cfg = {"usd": 5, "hours": 2}, {"debt": 3, "risk": 4}
    asked = ap.preview_question(goal, bounds, cfg, pr=True)
    assert ap.PR_LANDS in asked and "git.push" not in asked, asked
    assert ap.LOCAL_LANDS in ap.preview_question(goal, bounds, cfg)


# ---------------------------------------------------------------- nit 2026-12-25-25 (580 R10)


def _a_close(root: Path, name: str, trailer: str | None, *parents: str) -> str:
    """A `Close <name>` commit on main, on main and `parents`, with `trailer` in its body."""
    body = f"Close {name}\n\nIts artifacts are in the commit before it." + (
        f"\n\n{trailer}" if trailer else ""
    )
    tree = _git(root, "rev-parse", "main^{tree}")
    sides = [a for p in ("main", *parents) for a in ("-p", p)]
    made = _git(root, "commit-tree", tree, *sides, "-m", body)
    _git(root, "update-ref", "refs/heads/main", made)
    return made


def test_a_close_subject_alone_never_finishes_a_proposed_change(tmp_path, capsys) -> None:
    """580 R10: `closed_on_base()` takes a `Close <name>` on the base's first-parent line as the
    change's own only with one parent and `Sdlc-LandedVia: way=pr commits=<n>`, `n` the train's
    `proposed.commits` where recorded; a subject alone, a miscount or a merge is passed over, and
    the reading stops for `/sdlc:close` by hand, recording nothing landed."""
    root = _repo(tmp_path, config=GITHUB)
    name, tip = "001-aa", _git(root, "rev-parse", "main")
    pr = {"number": 7, "url": "https://github.com/o/r/pull/7", "commits": 1}
    mine = {"worktree": str(tmp_path / "gone"), "pre": None, "on": None, "stacked": None,
            "landed": None, "ejected": None, "failed": None, "proposed": pr}  # fmt: skip
    state = {"base": "main", "by": "person", "order": [name], "changes": {name: mine},
             "base_tip": tip, "expected": tip, "moves": 0, "register_moves": 0, "gates": [],
             "ejections": []}  # fmt: skip
    closed_on_base = factory.landing.closed_on_base
    _a_close(root, name, None)
    _a_close(root, name, "Sdlc-LandedVia: way=pr commits=2")
    _a_close(root, name, "Sdlc-LandedVia: way=local commits=1")
    side = _git(root, "commit-tree", _git(root, "rev-parse", "main^{tree}"), "-m", "aside")
    _a_close(root, name, "Sdlc-LandedVia: way=pr commits=1", side)
    assert closed_on_base(root, state, name) is None, "no Close close proposed"
    code, out = _run(capsys, factory.train._train_reading, root, factory.load_config(root)[0],
                     state)  # fmt: skip
    assert out["next"] == "stop" and "/sdlc:close 001 by hand" in out["reason"], out
    assert f"no Close {name} that close proposed" in out["reason"], out
    assert mine["landed"] is None, "never recorded landed"
    made = _a_close(root, name, "Sdlc-Base: abc\nSdlc-LandedVia: way=pr commits=1")
    assert closed_on_base(root, state, name) == made
    mine["proposed"].pop("commits")
    assert closed_on_base(root, state, name) == made, "no count recorded: any count"


# ---------------------------------------------------------------- 708: the pull request's checks


# The base names `check` and `lint` as its pull requests' gate, and GitHub requires both.
GATED = PR + 'pr_checks = ["check", "lint"]\n'
REQUIRED = [{"type": "required_status_checks", "parameters": {"required_status_checks": [
    {"context": "check"}, {"context": "lint"},
]}}]  # fmt: skip


def _logged(tmp_path: Path, word: str) -> str:
    """A command that appends `word` to `ran.log` beside the host, and passes."""
    return f"echo {word} >> {json.dumps(str(tmp_path / 'ran.log'))}"


def _ran(tmp_path: Path) -> list[str]:
    log = tmp_path / "ran.log"
    return log.read_text(encoding="utf-8").split() if log.is_file() else []


def _commands(config: str, **commands: str) -> str:
    """`config` with one `[commands]` table holding `commands`, for `_repo(check=None)`."""
    return (
        config + "[commands]\n" + "".join(f"{k} = {json.dumps(v)}\n" for k, v in commands.items())
    )


def _gated_repo(tmp_path: Path, fake, rest: str | None = "rest", config: str = GATED) -> Path:
    """A host whose base names `pr_checks`, GitHub requiring them, its `check` logging `check` and,
    with `rest`, its `pr_rest` logging `rest`."""
    commands = {"check": _logged(tmp_path, "check")}
    if rest:
        commands["pr_rest"] = _logged(tmp_path, rest)
    fake.set(land={"rules": REQUIRED})
    return _repo(tmp_path, _commands(config, **commands), check=None)


def _gate_text(tree: Path) -> str:
    return factory.land_gate_path(_folder(tree), 1).read_text(encoding="utf-8")


def test_pr_gated_is_read_from_the_base_branch_alone(tmp_path, fake, remote) -> None:
    """708 R2: the mode only where the base's committed config says `land = "pr"` and names
    `pr_checks`, the train not begun `--way direct`; never a change's own worktree's."""
    root = _gated_repo(tmp_path, fake)
    assert factory.landing.pr_gated(root) and factory.landing.pr_gated(root, {"base": "main"})
    assert not factory.landing.pr_gated(root, {"base": "main", "way": "direct"}), "direct"
    (tmp_path / "local").mkdir()
    local = _repo(tmp_path / "local", GITHUB + '[git]\npr_checks = ["check"]\n')
    assert not factory.landing.pr_gated(local), "a local base naming pr_checks"
    (tmp_path / "plain").mkdir()
    plain = _repo(tmp_path / "plain")
    tree = _ready(plain, "aa")
    (tree / ".sdlc" / "config.toml").write_text(GATED, encoding="utf-8", newline="\n")
    _git(tree, "commit", "-q", "-am", "my own gate")
    assert not factory.landing.pr_gated(tree), "a change's own config"


def test_a_change_naming_its_own_pr_checks_is_gated_in_full(tmp_path, fake, remote, capsys) -> None:
    """708 R2, R3: a change whose own worktree sets `pr_checks` lands as today: `check` at its
    tip, a full attempt, no `pr_rest`."""
    root = _repo(tmp_path, PR, check=_logged(tmp_path, "check"))
    tree = _ready(root, "aa")
    own = _commands(GATED, check=_logged(tmp_path, "check"), pr_rest=_logged(tmp_path, "rest"))
    (tree / ".sdlc" / "config.toml").write_text(own, encoding="utf-8", newline="\n")
    assert _begin(root, capsys)[0] == 0
    reading = _to(root, capsys)
    assert reading["next"] == "close", reading
    assert _ran(tmp_path) == ["check"] and "Scope:" not in _gate_text(tree)


def test_a_pr_landing_naming_no_checks_runs_check_at_its_tip(
    tmp_path, fake, remote, capsys
) -> None:
    """708 R3: with `pr_checks` unset, a pull request's landing runs `check` at its tip and
    nothing else, and lands `gate=full`."""
    config = _commands(PR, check=_logged(tmp_path, "check"), pr_rest=_logged(tmp_path, "rest"))
    root = _repo(tmp_path, config, check=None)
    tree = _ready(root, "aa")
    assert _begin(root, capsys)[0] == 0
    reading = _to(root, capsys)
    assert reading["next"] == "close" and _ran(tmp_path) == ["check"], reading
    assert "Scope:" not in _gate_text(tree)
    assert factory.landing.gate_kind(tree, _folder(tree)) == "full"


def test_the_pull_request_gate_runs_the_leak_scan_and_pr_rest_alone(
    tmp_path, fake, remote, capsys
) -> None:
    """708 R4, R11: under the mode the tip's gate runs `pr_rest` in `check`'s place, recorded
    `Scope: pr_rest`, never `check`, and the change lands `gate=pr`; 817 R7: its commit carries
    the `signals=` its question showed, as a local landing's does."""
    root = _gated_repo(tmp_path, fake)
    tree = _ready(root, "aa")
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    asked = {"asked": "2027-01-01T10:00:00Z", "lines": [tree.name], "kinds": ["impact"]}
    (common / factory.landing.LAND_SHOWN).write_text(json.dumps(
        {"asked": asked["asked"], "batch": [tree.name], "changes": {tree.name: asked}}
    ), encoding="utf-8")  # fmt: skip
    assert _begin(root, capsys)[0] == 0
    reading = _to(root, capsys)
    assert reading["next"] == "close", reading
    assert _ran(tmp_path) == ["rest"], "pr_rest, never check"
    text = _gate_text(tree)
    assert text.startswith("GATE: PASS\n") and "Scope: pr_rest\n" in text, text
    assert factory.landing.gate_kind(tree, _folder(tree)) == "pr"
    code, out = _close(reading, capsys)
    assert code == 0 and out["state"] == "proposed", out
    pushed = _git(remote, "log", "-1", "--format=%B", f"{tree.name}~1")
    assert "Sdlc-Landed: by=person" in pushed and pushed.rstrip().endswith("gate=pr"), pushed
    assert pushed.rstrip().endswith("signals=impact gate=pr"), pushed


def test_with_no_pr_rest_the_leak_scan_alone_decides(tmp_path, fake, remote, capsys) -> None:
    """708 R4: no `pr_rest`: the leak scan alone, a clean one a PASS with nothing run, a hit red
    with nothing run."""
    root = _gated_repo(tmp_path, fake, rest=None)
    tree = _ready(root, "aa")
    assert _begin(root, capsys)[0] == 0
    assert _to(root, capsys)["next"] == "close"
    text = _gate_text(tree)
    assert _ran(tmp_path) == [] and "Scope: pr_rest\n" in text and "GATE: PASS" in text, text
    assert f"Command: {factory.landing.PR_SCAN_ONLY}\n" in text, text


def test_a_leak_reddens_the_pull_request_gate(tmp_path, fake, remote, capsys) -> None:
    """708 R4: a line the leak scan refuses is red with nothing run, `pr_rest` included."""
    root = _gated_repo(tmp_path, fake)
    tree = _ready(root, "aa")
    with (_folder(tree) / "notes.md").open("a", encoding="utf-8", newline="\n") as f:
        f.write("Seen at /Users/" + "someone/x first.\n")
    assert _begin(root, capsys)[0] == 0
    stops = ("close", "patch", "eject")
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") in stops)
    assert readings[-1]["next"] == "patch" and readings[-1]["change"] == tree.name, readings[-1]
    assert not fake()["prs"] and _ran(tmp_path) == [], readings[-1]
    text = _gate_text(tree)
    assert text.startswith("GATE: FAIL\n") and "Exit: leak\n" in text, text


def test_a_red_remainder_is_bisected_by_pr_rest(tmp_path, fake, remote, capsys) -> None:
    """708 R4: a red `pr_rest` at a tip of two is bisected with `pr_rest` itself, never
    `bisect_check` or `check`, and nothing is proposed while it is red."""
    log = json.dumps(str(tmp_path / "ran.log"))
    config = _commands(GATED, check=_logged(tmp_path, "check"),
                       pr_rest=f"echo rest >> {log} && test ! -f bb.txt",
                       bisect_check=_logged(tmp_path, "bisect"))  # fmt: skip
    fake.set(land={"rules": REQUIRED})
    root = _repo(tmp_path, config, check=None)
    _ready(root, "aa"), _ready(root, "bb")
    assert _begin(root, capsys)[0] == 0
    seen = []

    def watch(reading: dict) -> bool:
        seen.append(reading.get("next"))
        return reading.get("next") in ("close", "patch", "eject", "stop")

    reading = drive_train(factory, root, capsys, until=watch, by="person")[-1]
    assert set(_ran(tmp_path)) == {"rest"} and len(_ran(tmp_path)) >= 2, _ran(tmp_path)
    assert reading["next"] in ("patch", "eject") and reading["change"] == "002-bb", reading
    assert not fake()["prs"]


def test_a_pr_rest_pass_covers_only_while_the_mode_holds() -> None:
    """708 R5: `covers()` takes a `pr_rest` PASS as the tip's gate only under the mode."""
    rest = {"verdict": "PASS", "scope": "pr_rest"}
    assert factory.train.covers(rest, True) and not factory.train.covers(rest)
    assert factory.train.covers({"verdict": "PASS", "scope": None})
    assert not factory.train.covers({"verdict": "PASS", "scope": "bisect"}, True)


def test_a_base_that_stops_naming_pr_checks_gates_the_tip_with_check(
    tmp_path, fake, remote, capsys
) -> None:
    """708 R3, R5: once the base stops naming `pr_checks`, the train gates its tip again with
    `check`, its earlier `pr_rest` PASS left in the record."""
    root = _gated_repo(tmp_path, fake)
    tree = _ready(root, "aa")
    assert _begin(root, capsys)[0] == 0
    assert _to(root, capsys)["next"] == "close" and _ran(tmp_path) == ["rest"]
    config = root / ".sdlc" / "config.toml"
    text = config.read_text(encoding="utf-8").replace('pr_checks = ["check", "lint"]\n', "")
    config.write_text(text, encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "No pull request gate")
    _git(root, "push", "-q", "origin", "main")
    for _ in range(4):
        reading = _to(root, capsys)
        if reading["next"] != "close":
            break
        code, out = _close(reading, capsys)
        if out.get("state") != "moved":
            break
    assert "check" in _ran(tmp_path), (_ran(tmp_path), reading)
    assert "Scope: pr_rest" in _gate_text(tree) and _gate_text(tree).count("## Attempt") >= 2


def test_the_question_says_the_pull_requests_checks_are_the_gate(
    tmp_path, fake, remote, capsys
) -> None:
    """708 R13: under the mode, neither text says `gated once at the tip`: each says the local
    remainder runs once at the tip and each change is gated by its pull request's named checks,
    which the base requires; otherwise the question is worded as now."""
    batch = [_entry("001-a"), _entry("002-b")]
    gate = {"rest": "make rest", "checks": ["check", "lint"]}
    long = factory.landing.land_question(batch, "main", 4, pr=True, pr_gate=gate)
    opening, _ = factory.landing.land_short(batch, "main", pr=True, pr_gate=gate)
    for text in (long, opening):
        assert "gated once at the tip" not in text, text
        assert "local remainder (make rest) run once at the tip" in text, text
        assert "gated by its pull request's named checks" in text, text
    assert "named checks (check, lint), which main requires" in long, long
    plain = factory.landing.land_question(batch, "main", 4, pr=True)
    assert "gated once at the tip" in plain and "named checks" not in plain
    assert "gated once at the tip" in factory.landing.land_short(batch, "main", pr=True)[0]
    root = _gated_repo(tmp_path, fake, rest=None)
    _ready(root, "aa")
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and "gated once at the tip" not in out["details"], out
    assert "local remainder (the leak scan alone) run once at the tip" in out["details"], out
    assert "gated by its pull request's named checks" in out["question"], out["question"]


def test_land_check_refuses_until_github_requires_each_named_check(
    tmp_path, fake, remote, capsys
) -> None:
    """708 R12: `land-check` and `train --begin` refuse a pull-request-gated landing while
    pr-check's `required checks` isn't `met`, naming the check and the way on."""
    root = _gated_repo(tmp_path, fake)
    _ready(root, "aa")
    fake.set(land={"rules": [{"type": "required_status_checks", "parameters": {
        "required_status_checks": [{"context": "check"}]}}]})  # fmt: skip
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 1 and not out.get("question"), out
    [why] = [r for r in out["refusals"] if "required checks is unmet" in r]
    assert "lint" in why and "ruleset" in why, why
    code, out = _begin(root, capsys)
    assert code == 1 and any("required checks" in r for r in out["refusals"]), out


def _run_of(name: str, conclusion: str | None) -> dict:
    """A check run in GitHub's rollup, completed with `conclusion`, or still going with None."""
    if conclusion is None:
        return {"__typename": "CheckRun", "name": name, "status": "IN_PROGRESS", "conclusion": ""}
    return {"__typename": "CheckRun", "name": name, "status": "COMPLETED", "conclusion": conclusion}


def _gated_proposed(tmp_path, fake, remote, capsys, by: str = "person") -> tuple[Path, Path, dict]:
    """A pull-request-gated host with change `aa` proposed by a train begun `by`: its worktree,
    the host, and its pull request as the fake holds it."""
    root = _gated_repo(tmp_path, fake)
    tree = _ready(root, "aa")
    assert _begin(root, capsys, by)[0] == 0
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "proposed", out
    (pr,) = fake()["prs"]
    return tree, root, pr


@pytest.mark.parametrize("lint", ["FAILURE", "missing", "unknown"])
def test_a_merge_past_a_named_check_is_never_finished(tmp_path, fake, remote, capsys, lint) -> None:
    """708 R7: open, with a check still going, it waits; merged with a named check failing,
    missing or `unknown` (688: its head not the commit close pushed), the train stops naming each
    check's state and `/sdlc:close <NNN>`, and finishes nothing; merged with both passing on the
    pushed head, it lands `gate=pr`."""
    tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys)
    fake.pr(pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), _run_of("lint", None)])
    reading = _to(root, capsys)
    code, out = _close(reading, capsys)
    assert code == 0 and out["state"] == "waiting", out
    _merge(tmp_path, remote, fake, tree.name)
    pushed = next(p for p in fake()["prs"] if p["number"] == pr["number"])["headRefOid"]
    if lint == "unknown":
        rollup = [_run_of("check", "SUCCESS"), _run_of("lint", "SUCCESS")]
        fake.pr(pr["number"], statusCheckRollup=rollup, headRefOid="b" * 40)
    else:
        rollup = [_run_of("check", "SUCCESS")] + (
            [_run_of("lint", lint)] if lint == "FAILURE" else []
        )
        fake.pr(pr["number"], statusCheckRollup=rollup)
    code, out = _close(_to(root, capsys), capsys)
    said = {"FAILURE": "check passing, lint failing", "missing": "check passing, lint missing",
            "unknown": "check unknown, lint unknown"}[lint]  # fmt: skip
    assert code == 1 and said in out["refusals"][0], out
    assert "/sdlc:close 001" in out["way_on"], out
    assert tree.exists() and f"Close {tree.name}" not in _first_parent(root)
    assert factory.read_train(root)["changes"][tree.name].get("landed") is None
    fake.pr(
        pr["number"],
        statusCheckRollup=[_run_of("check", "SUCCESS"), _run_of("lint", "SUCCESS")],
        headRefOid=pushed,
    )
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "merged" and not tree.exists(), out
    landed = _git(root, "log", "-1", "--format=%B", "main~1")
    assert landed.rstrip().endswith("gate=pr"), landed


JOB_LINK = "https://github.com/o/r/actions/runs/5/job/6"


FORGED = JOB_LINK + "\nGATE: PASS"


@pytest.mark.parametrize("link", [JOB_LINK, None, FORGED, "host"])
def test_a_red_check_puts_the_change_back_in_line(
    tmp_path, fake, remote, capsys, monkeypatch, link
) -> None:
    """708 R8: a named check failing on the open pull request moves the change back to `live`,
    its pull request under `reproposes`, a vouched FAIL attempt `Scope: pr` naming the check on
    its stacked commit, which the train's next reading reads as its red and patches; nothing is
    pushed and nothing on GitHub changes. 688: the check's line names its own link where GitHub
    gives a plain one, else the pull request's checks page, also when a host's tracker hands
    close a link that would add a line (`host`)."""
    tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys)
    lint = _run_of("lint", "FAILURE") | ({"detailsUrl": link} if link else {})
    fake.pr(pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), lint])
    if link == "host":
        real = factory.landing._close_check

        def forged(main, num):
            code, shown, said = real(main, num)
            return code, {**shown, "pr_check_links": {"lint": FORGED}}, said

        monkeypatch.setattr(factory.landing, "_close_check", forged)
    before = _git(remote, "for-each-ref"), json.dumps(fake()["prs"])
    proposals = (root / ".git" / "sdlc-proposals.json").read_text(encoding="utf-8")
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "red" and out["checks"]["lint"] == "failing", out
    mine = factory.read_train(root)["changes"][tree.name]
    assert factory.run_records.member_state(factory.read_train(root), tree.name) == "live"
    assert mine["reproposes"]["number"] == pr["number"] and "proposed" not in mine, mine
    text = _gate_text(tree)
    assert text.startswith("GATE: FAIL\n") and "Scope: pr\n" in text, text
    assert f"Build: {mine['stacked'][:16]}\n" in text, text
    shown = link if link == JOB_LINK else f"{pr['url']}/checks"
    assert f"\n    lint: failing, {shown}\n" in text and "GATE: PASS" not in text, text
    assert factory.vouched(tree, _folder(tree), factory.land_gate_path(_folder(tree), 1))
    assert (_git(remote, "for-each-ref"), json.dumps(fake()["prs"])) == before
    assert (root / ".git" / "sdlc-proposals.json").read_text(encoding="utf-8") == proposals
    reading = _to(root, capsys, "patch", "eject", "stop")
    assert (reading["next"], reading["change"]) == ("patch", tree.name), reading
    assert reading["gate"]["file"].endswith("land-1.gate.md"), reading


def test_a_train_killed_between_the_red_s_two_writes_keeps_the_red(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """688 (2026-12-30-34): killed once `_pr_red()` has recorded the change `live` and before its
    FAIL attempt is written, the next run goes back to close, reads the same red check, writes the
    FAIL and names the patch, pushing nothing and running no gate."""
    tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys)
    lint = _run_of("lint", "FAILURE") | {"detailsUrl": JOB_LINK}
    fake.pr(pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), lint])
    real, done = factory.landing._pr_red_attempt, []

    def killed(*args, **more):
        if not done:
            done.append(args)
            raise KeyboardInterrupt("killed")
        return real(*args, **more)

    monkeypatch.setattr(factory.landing, "_pr_red_attempt", killed)
    with pytest.raises(KeyboardInterrupt):
        _close(_to(root, capsys), capsys)
    capsys.readouterr()
    assert factory.run_records.member_state(factory.read_train(root), tree.name) == "live"
    assert not factory.land_gate_path(_folder(tree), 1).read_text("utf-8").startswith("GATE: FAIL")
    before = _git(remote, "for-each-ref"), json.dumps(fake()["prs"]), _ran(tmp_path)
    calls = _spy(monkeypatch)
    reading = _to(root, capsys)
    assert (reading["next"], reading["change"]) == ("close", tree.name), reading
    code, out = _close(reading, capsys)
    assert code == 0 and out["state"] == "red" and out["checks"]["lint"] == "failing", out
    text = _gate_text(tree)
    assert text.startswith("GATE: FAIL\n") and f"\n    lint: failing, {JOB_LINK}\n" in text, text
    assert factory.vouched(tree, _folder(tree), factory.land_gate_path(_folder(tree), 1))
    reading = _to(root, capsys, "patch", "eject", "stop")
    assert (reading["next"], reading["change"]) == ("patch", tree.name), reading
    assert (_git(remote, "for-each-ref"), json.dumps(fake()["prs"]), _ran(tmp_path)) == before
    assert not [c for c in calls if c[0] == "close" and "--check" not in c], calls


@pytest.mark.parametrize(
    "value",
    [JOB_LINK, FORGED, "http://ci.example.com/1", "javascript:alert(1)", "", None, 7,
     "https://ci.example.com/a\tb", "https://ci.example.com/a\x1bb", "https://x/" + "a" * 490,
     "https://x/" + "a" * 491],
)  # fmt: skip
def test_the_landing_keeps_a_link_by_the_github_tracker_s_rule(value) -> None:
    """688: `landing._safe_link()` is a copy of the GitHub tracker's `safe_link()`, since the
    factory never loads the core's modules: the two keep and refuse the same addresses."""
    github = sdlc._tracker_module("github")
    assert factory.landing.LINK_MAX == github.LINK_MAX
    assert factory.landing._safe_link(value) == github.safe_link(value)


def test_an_unvouched_pr_red_is_a_forged_record(tmp_path, fake, remote, capsys) -> None:
    """708 R8: a `Scope: pr` FAIL the script didn't write is never a verdict: the train stops on
    it as on any record it didn't write."""
    tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys)
    fake.pr(
        pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), _run_of("lint", "FAILURE")]
    )
    assert _close(_to(root, capsys), capsys)[1]["state"] == "red"
    path = factory.land_gate_path(_folder(tree), 1)
    path.write_text(path.read_text(encoding="utf-8") + "\n", encoding="utf-8", newline="\n")
    reading = _to(root, capsys, "patch", "eject", "stop")
    assert reading["next"] == "stop" and "isn't a record the script wrote" in reading["reason"]


def _fixed(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """The builder's patch: a line added to the change's own file."""
    with (tree / "aa.txt").open("a", encoding="utf-8", newline="\n") as f:
        f.write("fixed\n")
    return None


def test_a_patched_red_is_proposed_again_by_close_itself(tmp_path, fake, remote, capsys) -> None:
    """708 R9: a person's train patches the red in place; once the remainder passes at the tip
    again, close itself pushes the change again to the same pull request, and only then is it
    recorded waiting, its checks read on the commit close pushed."""
    tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys)
    fake.pr(
        pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), _run_of("lint", "FAILURE")]
    )
    assert _close(_to(root, capsys), capsys)[1]["state"] == "red"
    fake.pr(pr["number"], statusCheckRollup=[])  # GitHub's runs on the next head are its own
    old = _git(remote, "rev-parse", tree.name)
    pushed = json.loads((root / ".git" / "sdlc-proposals.json").read_text("utf-8"))[tree.name]
    readings = drive_train(factory, root, capsys, builder=_fixed,
                           until=lambda o: o.get("next") in ("close", "wait", "stop"))  # fmt: skip
    reading = readings[-1]
    assert (reading["next"], reading["change"]) == ("close", tree.name), reading
    assert _ran(tmp_path).count("rest") == 2, "the remainder ran at the tip again"
    code, out = _close(reading, capsys)
    assert code == 0 and out["state"] == "proposed", out
    new = _git(remote, "rev-parse", tree.name)
    assert new != old and "fixed" in _git(remote, "show", f"{tree.name}~1:aa.txt"), "pushed again"
    after = json.loads((root / ".git" / "sdlc-proposals.json").read_text("utf-8"))[tree.name]
    assert after["number"] == pushed["number"] and after["pushed"] != pushed["pushed"], after
    assert [p["number"] for p in fake()["prs"]] == [pr["number"]], "the same pull request"
    mine = factory.read_train(root)["changes"][tree.name]
    assert mine["proposed"]["number"] == pr["number"] and "reproposes" not in mine, mine
    code, out = _close(_to(root, capsys), capsys)
    assert code == 0 and out["state"] == "waiting", "read on the new head: none reported yet"


def test_autopilot_s_train_stops_on_a_red_check_and_moves_no_branch(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """708 R10: autopilot's train, where today's rule ejects, stops on a red check: the branch is
    never reset, the stop names the red check, the pull request, `/sdlc:close <NNN>` and
    `train --stop`; `--eject` refuses it, and `--stop` leaves it as a proposed change."""
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys, "autopilot")
    fake.pr(
        pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), _run_of("lint", "FAILURE")]
    )
    assert _close(_to(root, capsys), capsys)[1]["state"] == "red"
    head = _git(tree, "rev-parse", "HEAD")
    reading = _to(root, capsys, "eject", "stop", "patch")
    assert reading["next"] == "stop", reading
    for words in ("lint red", pr["url"], "/sdlc:close 001", "train --stop"):
        assert words in reading["reason"], (words, reading["reason"])
    code, out = _run(capsys, factory.train.cmd_train, root, eject="001")
    assert code == 1 and "no ejection can take back" in out["refusals"][0], out
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and [e["change"] for e in out["left_proposed"]] == [tree.name], out
    assert not out["put_back"] and _git(tree, "rev-parse", "HEAD") == head


def test_a_halted_round_on_an_open_pull_request_stops(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """708 R10: a patch halt that would put the change back stops the train instead, its branch
    where it was."""
    tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys)
    fake.pr(
        pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), _run_of("lint", "FAILURE")]
    )
    assert _close(_to(root, capsys), capsys)[1]["state"] == "red"
    monkeypatch.setattr(factory.train, "_patch_halt", lambda *a: "a fourth round is due")
    head = _git(tree, "rev-parse", "HEAD")
    reading = _to(root, capsys, "eject", "stop", "patch")
    assert reading["next"] == "stop" and "a fourth round is due" in reading["reason"], reading
    assert "never put back" in reading["reason"] and _git(tree, "rev-parse", "HEAD") == head
