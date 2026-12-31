"""What the landing train's test files share: `factory.py` and `sdlc.py` loaded by path, once for
the family, the scratch host and its ready changes, and the stand-in replies a train's agents
give. A helper one file alone uses lives in that file. Imported by name, never copied.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import intents
import pytest
from factory_helpers import ROOT, _folder, _load, _recorded
from train_driver import ask_first, asked, drive_train, verdict, verified

sdlc = _load("sdlc_for_train", ROOT / "scripts" / "sdlc.py")
factory = _load("factory_train", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
# The reviewers a round of these changes expects: the full depth, and the docs reviewer, which a
# diff touching README.md, a path outside tests/, calls in (227).
REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]


INBOX = ".sdlc/work/inbox.md"
REGISTER = "# Inbox\n\n> The register.\n\n## [2026-10-01-1] [idea] Keep drafts\n\nThe first.\n"


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    )
    return out.stdout.strip()


def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    capsys.readouterr()
    code = fn(*args, **kwargs)
    return code, json.loads(capsys.readouterr().out)


def _plain_repo(tmp_path: Path) -> Path:
    """A repo with a register, its changes made by `sdlc.py new` in process: no `uv`."""
    root = tmp_path / "repo"
    root.mkdir()
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / INBOX).write_text(REGISTER, encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _shipped(root: Path, slug: str, counter: bool = True) -> tuple[Path, Path]:
    """A change opened in its worktree, built and shipped, its commit made by hand as
    `/sdlc:ship` makes it. Without `counter`, `.sdlc/last-id` is left out of its commit, so two
    such branches rebase onto each other with nothing to conflict on."""
    assert sdlc.cmd_new(root, slug, 1, None, worktree=True) == 0
    branch = next(b for _, b in sdlc.worktrees(root) if b.endswith(f"-{slug}"))
    tree = root / ".claude" / "worktrees" / branch
    folder = tree / ".sdlc" / "work" / branch
    intent = intents.write(folder / "intent.md")
    intent.write_text(
        intent.read_text(encoding="utf-8").replace("impact:\n", "impact: none\n", 1),
        "utf-8",
        newline="\n",
    )
    if not counter:
        (tree / ".sdlc" / "last-id").unlink()
    (tree / f"{branch}.txt").write_text("the change\n", encoding="utf-8", newline="\n")
    assert sdlc.cmd_ship(tree, branch.split("-")[0], add=[f"{branch}.txt"]) == 0
    _git(tree, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", f"ship {branch}")
    return tree, folder


def _repo(tmp_path: Path, check: str | None = None, light: bool = True) -> Path:
    """A scratch host on `main`; with `check`, its base branch names that `[commands] check`; with
    `light`, as most real runs are, it lists a sensitive path no change here touches, so a run
    reviews at the light depth (`LIGHT_LISTED`); a test that needs the full depth passes
    `light=False`."""
    root = tmp_path / "host"
    root.mkdir()
    (root / "README.md").write_text("one\ntwo\nthree\n", encoding="utf-8", newline="\n")
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / INBOX).write_text(REGISTER, encoding="utf-8", newline="\n")
    body = f"[commands]\ncheck = {json.dumps(check)}\n" if check is not None else ""
    config = _config(body, light)
    if config:
        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _config(body: str, light: bool = True) -> str:
    """A base branch's `.sdlc/config.toml` holding `body`, as a test writes it whole after
    `_repo()`; with `light`, the light listing first (`LIGHT_LISTED`), so a key appended after
    `body` still lands under its last table. A body with a `[review]` table of its own passes
    `light=False`."""
    return LIGHT_LISTED.lstrip("\n") + "\n" + body if light else body


def _ready(
    root: Path,
    slug: str,
    edit: dict[str, str],
    tier: int = 1,
    gone: tuple[str, ...] = (),
    reported: bool = True,
) -> Path:
    """A change made by `sdlc.py new`, in process (`uv`'s path is `test_adoption.py`'s and the
    `train --run` tests'), built (each path in `edit` written, each in `gone` deleted), at `stage:
    test` with the approver's READY and a minor impact, one build round every reviewer passed, as a
    factory run leaves one. Returns its worktree. With `reported` false the round is built but
    holds no report, snapshot or review yet, as when the builder's `check` runs (587)."""
    assert sdlc.cmd_new(root, slug, tier, None, worktree=True) == 0
    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    folder = tree / ".sdlc" / "work" / tree.name
    intent = intents.write(folder / "intent.md")
    text = intent.read_text(encoding="utf-8").replace("stage: plan", "stage: test")
    intent.write_text(text.replace("stage: design", "stage: test"), encoding="utf-8", newline="\n")
    if tier == 2:
        (folder / "spec.md").write_text(
            f"# {tree.name} — spec\n\n## Requirements\n\n1. R1. It does what {slug} says.\n",
            encoding="utf-8",
            newline="\n",
        )
        (folder / "plan.md").write_text(
            "# plan\n\n## Files to change\n\n- README.md\n", "utf-8", newline="\n"
        )
    (folder / "decision.md").write_text(
        "DECISION: READY\n\nIt does what it says.\n\n- IMPACT: minor — a test change\n",
        encoding="utf-8",
        newline="\n",
    )
    for path, content in edit.items():
        (tree / path).parent.mkdir(parents=True, exist_ok=True)
        (tree / path).write_text(content, encoding="utf-8", newline="\n")
    for path in gone:
        (tree / path).unlink()
    if not reported:
        return tree
    (folder / "build").mkdir()
    (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8", newline="\n")
    hashes = factory._tree_hashes(tree, "main")
    factory.snapshot_path(folder, 1).write_text(
        "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8", newline="\n"
    )
    config = root / ".sdlc" / "config.toml"
    _reviewed(folder, light=config.exists() and LIGHT_PATH in config.read_text("utf-8"))
    return tree


# A sensitive path no change here touches: a run on a base branch listing it reviews at the light
# depth, where the landing's own behaviour review still runs (651 R1).
LIGHT_PATH = "vault/**"
LIGHT_LISTED = f"\n[review]\nsensitive = {json.dumps([LIGHT_PATH])}\n"


def _reviewed(folder: Path, light: bool = False) -> None:
    """Round 1's reviews, every reviewer passing it, each vouched as a factory run leaves it; with
    `light`, the light depth's panel and those beside it, no security reviewer."""
    (folder / "reviews" / "round-1").mkdir(parents=True)
    for role in [r for r in REVIEWED if not (light and r == "security")]:
        (folder / "reviews" / "round-1" / f"{role}.md").write_text(
            verdict(factory, role), "utf-8", newline="\n"
        )
        _recorded(folder / "reviews" / "round-1" / f"{role}.md")


def _move(root: Path, n: int) -> None:
    """The base branch moves on, touching nothing a change does."""
    (root / f"elsewhere-{n}.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", f"elsewhere-{n}.txt")
    _git(root, "commit", "-q", "-m", f"main moves on, {n}")


def _begin(root: Path, capsys, by: str = "auto", *idents: str) -> dict:
    """Begin a train over `idents`, or over every ready change, by the person once the question
    is asked (`ask_first()`), as the land skill does."""
    names = list(idents) or [r["change"] for r in factory.parking.ready(root)]
    if by == "person":
        ask_first(factory, root, capsys, names)
    code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by=by)
    assert code == 0 and out["state"] == "begun", out
    return out


def _keeping(name: str):
    """Stand-ins for a landing round in which change `name`'s behaviour check asks for a change
    and the arbiter keeps it; every other reply passes."""

    def review(folder: Path, n: int, role: str) -> None:
        asks = folder.name == name and role == "behaviour"
        text = verdict(factory, role, "CHANGES", ("bb.txt:1: say more",)) if asks else None
        text = text or verdict(factory, role)
        (folder / "reviews" / f"land-{n}" / f"{role}.md").write_text(text, encoding="utf-8")
        _recorded(folder / "reviews" / f"land-{n}" / f"{role}.md")

    def arbitrate(folder: Path, found: dict) -> None:
        verified(factory, folder, found["round"], kept=asked(found))

    return review, arbitrate


@pytest.fixture
def ejecting(monkeypatch) -> None:
    """A train that ejects a gate's fault and stops on kept lines, as autopilot's does (581 R3),
    for the tests of the ejection itself: a person's or an auto train patches in place instead."""
    monkeypatch.setattr(factory.train, "TRAIN_PATCHERS", ())


def _three(
    tmp_path: Path, check: str | None = None, n: int = 3, light: bool = True
) -> tuple[Path, list[Path]]:
    """A host with three ready changes (or the first `n`), each editing a file of its own; with
    `light`, the default, each reviewed at the light depth (`_repo()`)."""
    root = _repo(tmp_path, check, light)
    slugs = ("aa", "bb", "cc")[:n]
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in slugs]
    return root, trees


def _first_parent(root: Path) -> list[str]:
    return _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()


def _state_file(root: Path) -> Path:
    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    return Path(common) / factory.run_records.TRAIN_STATE


def _gate_attempts(root: Path, rev: str, name: str) -> list[dict]:
    """Every gate attempt in change `name`'s `build/land-*.gate.md` files as commit `rev` holds
    them, oldest file first."""
    rel = f".sdlc/work/{name}/build"
    listed = _git(root, "ls-tree", "--name-only", rev, "--", rel + "/") or ""
    found: list[dict] = []
    for path in sorted(p for p in listed.splitlines() if p.endswith(".gate.md") and "land-" in p):
        text = _git(root, "show", f"{rev}:{path}")
        attempts: list[dict] = []
        for line in text.splitlines():
            if line.startswith("## Attempt "):
                attempts.append({"file": path})
            elif attempts and line.startswith("Verdict: "):
                attempts[-1]["verdict"] = line[len("Verdict: ") :]
            elif attempts and line.startswith("Build: "):
                attempts[-1]["build"] = line[len("Build: ") :]
        found += attempts
    return found


def _closes(root: Path) -> dict[str, str]:
    """Each landed change's own commit, by name, from its `Close` on the first-parent line."""
    log = _git(root, "log", "--first-parent", "--format=%H %s", "main").splitlines()
    return {
        line.split(" ", 1)[1][len("Close ") :]: _git(root, "rev-parse", f"{line.split()[0]}^")
        for line in log
        if line.split(" ", 1)[1].startswith("Close ")
    }


def _conflicting(
    tmp_path: Path,
    check: str | None = "true",
    tier2: bool = False,
    extra: dict | None = None,
    light: bool = True,
) -> tuple[Path, list[Path]]:
    """Two ready changes that edit README's first line: stacking the second conflicts. `extra` is
    more the second writes, which merges without a conflict; `light` as `_repo()` takes it."""
    root = _repo(tmp_path, check, light)
    first = _ready(root, "first", {"README.md": "first's one\ntwo\nthree\n"})
    second = _ready(
        root,
        "second",
        {"README.md": "second's one\ntwo\nthree\n", **(extra or {})},
        tier=2 if tier2 else 1,
    )
    return root, [first, second]


def _resolving(tree: Path, files: list[str]) -> None:
    assert files == ["README.md"], files
    (tree / "README.md").write_text("first's one, and second's\ntwo\nthree\n", encoding="utf-8")


def _red_while(flag: Path) -> str:
    """A check red at a tip holding the second change's resolution while `flag` exists: a gate
    fault in the second change alone, which bisection finds."""
    return f"test ! -f {flag} || ! grep -q second README.md"


def _no_resolver(tree: Path, files: list[str]) -> None:
    raise AssertionError(f"the resolver ran on a replayed resolution: {files}")


def _failed(root: Path, name: str) -> str | None:
    return json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][name]["failed"]


def _train_entry(root: Path, name: str) -> dict:
    return json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][name]


def _file_an_idea(root: Path, capsys, n: int) -> None:
    """Another session files an idea on the base branch: `inbox-commit`, a `File` commit."""
    text = (root / INBOX).read_text(encoding="utf-8")
    (root / INBOX).write_text(
        text + f"\n## [2026-10-02-{n}] [idea] Late {n}\n\nFiled meanwhile.\n", encoding="utf-8"
    )
    code, out = _run(capsys, sdlc.cmd_inbox_commit, root)
    assert code == 0, out


def _commit(root: Path, paths: dict[str, str], subject: str) -> str:
    for path, text in paths.items():
        (root / path).write_text(text, encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "--allow-empty", "-m", subject)
    return _git(root, "rev-parse", "HEAD")


def _waits(tree: Path) -> tuple[str, str | None]:
    rec = factory.run_records.read_land_step(
        (_folder(tree) / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    )
    return rec["step"], rec["waits"]


SCRIPT = ROOT / "plugins" / "factory" / "scripts" / "factory.py"


def _loop(root: Path, capsys) -> tuple[int, dict, str]:
    """`train --run` in process, its own steps each a subprocess: exit, JSON, progress lines."""
    capsys.readouterr()
    code = factory.train.cmd_train(root, run=True)
    said = capsys.readouterr()
    return code, json.loads(said.out), said.err


def _stubbed_loop(
    tmp_path: Path, capsys, monkeypatch, reading: dict, result: dict | None = None
) -> tuple[int, dict, list]:
    """`train --run` over a train that names `reading` once and `done` after, its steps' commands
    answering `result` (exit 0 and no JSON when None), with no process started: the loop's own
    stops, apart from the commands they follow. Returns its exit, its JSON and the groups run."""
    readings = iter([reading, {"next": "done"}])
    ran: list = []
    monkeypatch.setattr(factory.train, "_run_one", lambda main, argv, cwd: (0, next(readings), ""))

    def group(main: Path, members: list) -> list[dict]:
        ran.append(members)
        answer = {"code": 0, "said": "", "out": None, **(result or {})}
        return [{"argv": argv, **answer} for argv, _ in members]

    monkeypatch.setattr(factory.train, "_run_group", group)
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    return code, json.loads(capsys.readouterr().out), ran


def _step(nxt: str, **parts) -> dict:
    return {"next": nxt, "change": "002-bb", "worktree": "nowhere", "by": "auto", **parts}


def _answers(monkeypatch, results: list[dict]) -> list:
    """Each group the loop runs answers the next of `results` (the last once they run out), its
    waits between tries skipped: the groups run, as `_stubbed_loop()` returns them."""
    answers, ran = iter(results), []
    monkeypatch.setattr(factory.train, "LOCK_WAIT", 0)

    def group(main: Path, members: list) -> list[dict]:
        ran.append(members)
        answer = {"code": 0, "said": "", "out": None, **next(answers, results[-1])}
        return [{"argv": argv, **answer} for argv, _ in members]

    monkeypatch.setattr(factory.train, "_run_group", group)
    return ran


# How long a killed-loop test waits for its loop to reach the point it is killed at, in seconds:
# a bound on a hang, never a pause, since each poll ends the moment the marker file appears. The
# loop's startup takes a minute or more on a loaded machine; one bound for every kill test.
STARTED_WITHIN = 120


def _to_the_stack(root: Path, capsys, trees: list[Path], by: str = "person") -> None:
    """Begin a train over `trees` and drive it, in process, through each change's commit (its
    checks run first, as the land skill's Step 3 does): up to its first `stack`."""
    drive_train(factory, root, capsys, trees, by, until=lambda o: o.get("next") == "stack")


FIXED_REPORT = "Fixed.\n\n- FIXED: `bad.txt`\n\n## Evidence\n\n$ true\nexit: 0\n"


def _red_middle(tmp_path: Path) -> tuple[Path, list[Path]]:
    """Three ready changes, the middle one adding `bad.txt`, which the base branch's check
    refuses: a red tip the bisection lays on change 2."""
    root = _repo(tmp_path, "test ! -f bad.txt")
    trees = [
        _ready(root, "aa", {"aa.txt": "aa\n"}),
        _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}),
        _ready(root, "cc", {"cc.txt": "cc\n"}),
    ]
    return root, trees


def _fixing(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that removes what the gate refuses, and says so."""
    (tree / "bad.txt").unlink(missing_ok=True)
    return FIXED_REPORT


def _saying_more(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that makes the kept change: `bb.txt` says more."""
    (tree / "bb.txt").write_text("bb, and more\n", encoding="utf-8")
    return "Said more in bb.txt.\n\n## Evidence\n\n$ true\nexit: 0\n"


def _adding(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that adds a note each round and never reaches what the gate refuses."""
    (tree / f"note-{k}.txt").write_text(f"note {k}\n", encoding="utf-8")
    return f"Added note-{k}.txt.\n\n## Evidence\n\n$ true\nexit: 0\n"


SAYS_FAIL = 'if test -f bad.txt; then echo "FAIL bad.txt"; exit 1; fi'


def _claiming(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that says it fixed what the gate printed, and didn't."""
    (tree / f"note-{k}.txt").write_text(f"note {k}\n", encoding="utf-8")
    return "Fixed it.\n\n- FIXED: `FAIL bad.txt`\n\n## Evidence\n\n$ true\nexit: 0\n"


def _undoing(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder whose second round takes out the line its first added."""
    path = tree / "bb.txt"
    text = "bb\nalpha line\n" if k == 1 else "bb\n"
    path.write_text(text, encoding="utf-8")
    return f"Round {k}.\n\n## Evidence\n\n$ true\nexit: 0\n"


def _keeping_all(folder: Path, k: int, reviews: dict) -> None:
    """A patch round's arbiter that keeps every change asked."""
    lines = [f"- KEPT: {role}: {c}" for role, r in reviews.items() for c in r["changes"]
             if r["verdict"] == "CHANGES"]  # fmt: skip
    where = factory.patch_path(folder, k, "reviews") / factory.run_records.VERIFIED
    where.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _ruling(**by_why):
    """A stand-in marshal: its reply to each call by the call's `why` (`RULING: CONTINUE` for any
    other), each reading it answered kept in `.seen`. A value that is a list answers each call of
    that why in turn, its last again after."""
    seen: list[dict] = []

    def marshal(reading: dict) -> str | None:
        seen.append(reading)
        said = by_why.get(reading["why"], "RULING: CONTINUE\nWHY: as the rule says\n")
        if isinstance(said, list):
            k = sum(r["why"] == reading["why"] for r in seen)
            said = said[min(k, len(said)) - 1]
        return said

    marshal.seen = seen
    return marshal


def _keeping_once(name: str):
    """`_keeping()`'s landing round, its behaviour check asking only in the first landing round
    of the change's that it reads: a later round passes."""
    review, arbitrate = _keeping(name)
    first: list[int] = []

    def once(folder: Path, n: int, role: str) -> None:
        if folder.name == name and not first:
            first.append(n)
        if folder.name != name or n == first[0]:
            return review(folder, n, role)
        text = verdict(factory, role)
        (folder / "reviews" / f"land-{n}" / f"{role}.md").write_text(text, encoding="utf-8")
        _recorded(folder / "reviews" / f"land-{n}" / f"{role}.md")

    return once, arbitrate


def _asking_more(folder: Path, k: int, role: str) -> None:
    """A patch round's reviewers: behaviour asks for something new each round, never what an
    earlier round asked, so no loop of 581's halts the train."""
    asks = role == "behaviour"
    text = (
        verdict(factory, role, "CHANGES", (f"bb.txt:1: say more, part {k + 1}",)) if asks else None
    )
    reply = factory.patch_path(folder, k, "reviews") / f"{role}.md"
    reply.write_text(text or verdict(factory, role), encoding="utf-8")


def _adding_more(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that makes each round's kept change as a line of its own in `bb.txt`, so every
    round has code for its reviewers to read (651 R7)."""
    with (tree / "bb.txt").open("a", encoding="utf-8", newline="\n") as f:
        f.write(f"more, part {k}\n")
    return "Said more in bb.txt.\n\n## Evidence\n\n$ true\nexit: 0\n"


def _round_called(tmp_path: Path, capsys, marshal, n: int = 3, **more) -> tuple[Path, list, list]:
    """A person's train of `n` whose change 2's landing round keeps a line, and whose patch round
    for it keeps a new one: the reading asks the marshal (`round`) before a second round."""
    root, trees = _three(tmp_path, check="true", n=n)
    _begin(root, capsys, "person")
    review, arbitrate = _keeping_once(trees[1].name)
    readings = drive_train(
        factory, root, capsys, review=review, arbitrate=arbitrate, builder=_adding_more,
        patch_review=_asking_more, patch_arbitrate=_keeping_all, marshal=marshal, **more,
    )  # fmt: skip
    return root, trees, readings
