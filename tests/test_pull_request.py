"""Close landing a change through a pull request (527): `[git] land = "pr"`. The remote is a bare
repository on disk whose path names github.com, as the GitHub tracker asks of a remote, and `gh` is
`tests/conftest.py`'s fake, which merges a pull request in that repository the way GitHub does."""

from __future__ import annotations

import ast
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

import intents
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_pr", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()
board = sdlc._load_board()


def _owner(name: str):
    """The module that defines `name`: close's, or (726) a change's landing's, for a stand-in
    whose name a test is given."""
    return sdlc.land_change if hasattr(sdlc.land_change, name) else sdlc.closing


GITHUB = '[archive]\ntarget = "github"\n'
PR = GITHUB + '[git]\nland = "pr"\n'


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    )
    return out.stdout.strip()


def _repo(tmp_path: Path, config: str = PR, remote: bool = True) -> Path:
    """A repo that ignores its change worktrees, with `origin` a bare repo holding its `main`."""
    root = tmp_path / "repo"
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    (root / ".sdlc" / "work" / "inbox.md").write_text("# Register\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    if remote:
        bare = _bare(tmp_path)
        bare.parent.mkdir(parents=True)
        _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
        _git(root, "remote", "add", "origin", str(bare))
        _git(root, "push", "-q", "origin", "main")
    return root


def _bare(tmp_path: Path) -> Path:
    return tmp_path / "github.com" / "o" / "r.git"


# ---------------------------------------------------------------- phase 1: the key


def _config(root: Path, capsys) -> dict:
    capsys.readouterr()
    sdlc.cmd_config(root)
    return json.loads(capsys.readouterr().out)


@pytest.mark.parametrize("value", [None, "local"])
def test_a_local_land_leaves_config_s_output_as_it_was(tmp_path, capsys, value) -> None:
    """R1: unset or `local`, `config` says nothing of the key and warns of nothing."""
    root = _repo(tmp_path, f'[git]\nland = "{value}"\n' if value else "", remote=False)
    out = _config(root, capsys)
    assert "land" not in out["git"]
    assert not [w for w in out["warnings"] if "git.land" in w]
    assert sdlc.load_config(root)[0]["git"]["land"] == "local"


def test_config_names_pr_mode(tmp_path, capsys) -> None:
    """R1: `pr` is printed and is no warning."""
    out = _config(_repo(tmp_path, '[git]\nland = "pr"\n', remote=False), capsys)
    assert out["git"]["land"] == "pr"
    assert not [w for w in out["warnings"] if "git.land" in w]


@pytest.mark.parametrize("value, shown", [('"squash"', "squash"), ("true", "True")])
def test_another_land_is_a_warning(tmp_path, capsys, value, shown) -> None:
    """R1: any other value, a string or not, is a warning that names it."""
    out = _config(_repo(tmp_path, f"[git]\nland = {value}\n", remote=False), capsys)
    assert [w for w in out["warnings"] if "git.land must be local or pr" in w and shown in w]


def test_a_remote_tip_is_read_from_its_exact_ref(tmp_path) -> None:
    """708 R14: `ls-remote`'s pattern matches any ref ending in it, and git lists
    `refs/heads/a/refs/heads/main` before `refs/heads/main`: close's `_remote_tip()` and
    pr-check's `_base_line()` each take `main`'s own tip."""
    root = _repo(tmp_path)
    ours = _git(root, "rev-parse", "main")
    _git(root, "commit", "-q", "--allow-empty", "-m", "other")
    _git(root, "push", "-q", "origin", "HEAD:refs/heads/a/refs/heads/main")
    _git(root, "reset", "-q", "--hard", ours)
    listed = _git(root, "ls-remote", "origin", "refs/heads/main").splitlines()
    assert listed[0].endswith("refs/heads/a/refs/heads/main") and len(listed) == 2, listed
    close = sdlc.closing._Close.__new__(sdlc.closing._Close)
    close.main, close.remote = root, "origin"
    assert sdlc.closing._remote_tip(close, "main") == (ours, None)
    line, tip = sdlc.land_change._base_line(root, "main", "origin")
    assert (line["state"], tip) == ("met", ours), line


def _spied(monkeypatch) -> list[list[str]]:
    """Every git command run from here on, without its `git -C <path>`."""
    ran, run = [], subprocess.run

    def seen(args, *rest, **more):
        if isinstance(args, list) and args[:1] == ["git"]:
            ran.append(args[3:])
        return run(args, *rest, **more)

    monkeypatch.setattr(subprocess, "run", seen)
    return ran


def _remote_asks(monkeypatch) -> list[tuple[str, ...]]:
    """Every `closing._ask_remote` call from here on, its arguments, each still made: a bounded
    one runs through `Popen`, which `_spied()` doesn't see."""
    seen, ask = [], sdlc.closing._ask_remote

    def spy(main, *args, **more):
        seen.append(args)
        return ask(main, *args, **more)

    monkeypatch.setattr(sdlc.closing, "_ask_remote", spy)
    return seen


def _only_the_base_read(ran: list, asked: list) -> list:
    """What either spy saw reach the remote for anything but the base branch, or build a commit
    without a checkout: none, for a local landing (685 R15)."""
    base = ("refs/heads/main", "+refs/heads/main:")
    return [
        a for a in [*ran, *asked]
        if a[0] in ("merge-tree", "commit-tree")
        or (a[0] in ("fetch", "ls-remote") and not any(w.startswith(base) for w in a))
    ]  # fmt: skip


@pytest.mark.parametrize("land", ["", '[git]\nland = "local"\n'])
def test_a_local_close_stays_local(tmp_path, fake, remote, capsys, monkeypatch, land) -> None:
    """R2: with the key unset or `local`, close reads the remote's base branch alone (685), reads
    no pull request and writes no record, and says nothing of one."""
    root = _repo(tmp_path, GITHUB + land)
    _, branch = _shipped(root)
    ran, asked = _spied(monkeypatch), _remote_asks(monkeypatch)
    for flags in ({"check_only": True}, {}):
        code, out = _close(root, "001", capsys, monkeypatch, **flags)
        assert code == 0 and not {"state", "asks", "question", "pr", "land"} & set(out), out
        assert out["pull"]["state"] == "current", out
    assert asked and not _only_the_base_read(ran, asked), (ran, asked)
    assert _line(root, "main")[0] == f"Close {branch}"
    assert not fake.ran("pr") and not fake.ran("api", "graphql")
    assert not (root / ".git" / "sdlc-proposals.json").exists()


def test_an_unknown_land_is_refused_by_name(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R1: close never guesses at another value."""
    root = _repo(tmp_path, GITHUB + '[git]\nland = "squash"\n')
    tree, _ = _shipped(root)
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 1 and "'squash'" in out["refusals"][0] and tree.exists()


def _break_base(root: Path, keep: bool = False) -> str:
    """A commit on `main` that leaves its `.sdlc/config.toml` unparsable; `main`'s new tip. With
    `keep`, the checkout's own file goes back as it was, hidden from git, so only the commit is
    broken."""
    path = root / ".sdlc" / "config.toml"
    was = path.read_text(encoding="utf-8")
    path.write_text(was + "[git\n", encoding="utf-8")
    _git(root, "commit", "-q", "-am", "break the config")
    if keep:
        path.write_text(was, encoding="utf-8")
        _git(root, "update-index", "--assume-unchanged", ".sdlc/config.toml")
    return _git(root, "rev-parse", "main")


def test_an_unparsable_base_config_refuses_the_close(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """679: a base config that won't parse never reads as `local`: close and `--check` refuse,
    naming the base branch, and nothing is merged, committed, pushed or recorded."""
    root = _repo(tmp_path)
    tree, _ = _shipped(root)
    tip = _break_base(root)
    pushed = _refs(_bare(tmp_path))
    for flags in ({"check_only": True}, {}):
        code, out = _close(root, "001", capsys, monkeypatch, **flags)
        assert code == 1 and [r for r in out["refusals"] if "main" in r and "parse" in r], out
    assert _git(root, "rev-parse", "main") == tip and tree.exists()
    assert _refs(_bare(tmp_path)) == pushed and not _record(root) and not fake.ran("pr")


def test_an_unparsable_base_config_refuses_a_drop(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """679: `drop` refuses rather than say a `Drop` merge lands on the base, and a drop made
    before the config broke is refused at its close, the base left where it was."""
    root = _repo(tmp_path)
    assert sdlc.cmd_new(root, "thing", 1, None, worktree=True) == 0
    branch = next(b for _, b in sdlc.worktrees(root) if b.endswith("-thing"))
    tree = root / ".claude" / "worktrees" / branch
    _break_base(root)
    code, out = _dropped(root, tree, branch, capsys)
    assert code == 1 and [r for r in out["refusals"] if "main" in r and "parse" in r], out
    _git(root, "reset", "-q", "--hard", "HEAD~1")
    assert _dropped(root, tree, branch, capsys)[0] == 0
    tip = _break_base(root)
    for flags in ({"check_only": True}, {}):
        code, out = _close(root, "001", capsys, monkeypatch, **flags)
        assert code == 1 and [r for r in out["refusals"] if "main" in r and "parse" in r], out
    assert _git(root, "rev-parse", "main") == tip and tree.exists()


def test_a_base_with_no_config_still_lands_locally(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """679: no config on the base branch is the defaults, `land = "local"`, as before."""
    root = _repo(tmp_path)
    _git(root, "rm", "-q", ".sdlc/config.toml")
    _git(root, "commit", "-q", "-m", "no config")
    _, branch = _shipped(root)
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and _line(root, "main")[0] == f"Close {branch}", out
    assert not fake.ran("pr")


def test_the_change_that_turns_it_on_lands_here(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R3: `land` is the base branch's from before the merge, whatever the change or the main
    checkout's file says: the change that sets `pr` lands locally, and the next is proposed."""
    root = _repo(tmp_path, GITHUB)
    tree, first = _shipped(root, "first")
    (tree / ".sdlc" / "config.toml").write_text(PR, encoding="utf-8")
    _git(tree, "commit", "-q", "-am", "land through a pull request")
    code, _ = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and _line(root, "main")[0] == f"Close {first}" and not fake.ran("pr")
    _, second = _shipped(root, "second")
    code, out = _close(root, "002", capsys, monkeypatch)
    assert code == 0 and out["state"] == "proposed", out
    assert _line(root, "main")[0] == f"Close {first}"


def test_a_tag_named_as_the_base_branch_never_decides_the_route(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """682 R7: `land` is read at `refs/heads/<base>`, so a tag `main` on a commit whose config says
    `local`, beside the branch `main` that says `pr`, never sends the change the local way."""
    root = _repo(tmp_path)
    _shipped(root)
    _git(root, "checkout", "-q", "-b", "side")
    (root / ".sdlc" / "config.toml").write_text(GITHUB, encoding="utf-8")
    _git(root, "commit", "-q", "-am", "local on the side")
    _git(root, "tag", "main")
    _git(root, "checkout", "-q", "main")
    _git(root, "branch", "-q", "-D", "side")
    _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
    assert out.get("land") == "pr", out


def test_a_local_close_that_stopped_past_its_merge_stays_local(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R3: a rerun reads the base as it was before the merge, not the config the merge brought."""
    root = _repo(tmp_path, GITHUB)
    tree, branch = _shipped(root)
    (tree / ".sdlc" / "config.toml").write_text(PR, encoding="utf-8")
    _git(tree, "commit", "-q", "-am", "land through a pull request")

    def killed(*args):
        raise Stopped

    with monkeypatch.context() as m:
        m.setattr(sdlc.closing, "_step_verify", killed)
        with pytest.raises(Stopped):
            _close(root, "001", capsys, monkeypatch)
    assert _close(root, "001", capsys, monkeypatch)[0] == 0
    assert _line(root, "main")[0] == f"Close {branch}" and not fake.ran("pr")


def test_a_proposed_change_finishes_after_the_key_goes_back(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R3: its record decides, not the key."""
    root = _repo(tmp_path)
    _, branch = _proposed(root, capsys, monkeypatch)
    sha = _merge(tmp_path, remote, fake, branch)
    clone = _teammate(tmp_path, remote)
    _push_theirs(clone, "main", {".sdlc/config.toml": GITHUB}, "Back to local")
    _git(root, "pull", "-q", "--ff-only", "origin", "main")
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and out["state"] == "merged", out
    assert sha in _git(root, "rev-list", "main") and _line(root, "main")[0] == "Back to local"


# ---------------------------------------------------------------- phase 2: the tracker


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

        def ran(self, *start: str) -> list[list[str]]:
            return [c for c in self()["calls"] if c[: len(start)] == list(start)]

    return Fake()


def _tracker(home: Path):
    return sdlc._tracker_module("github").make(home, {"archive": {"target": "github"}})


CHANGE = {"branch": "001-thing", "base": "main", "title": "A thing", "body": "Why.\n", "sha": "a"}


def _never_merges(state: dict) -> None:
    """R5: no call this plugin makes merges a pull request or reviews one."""
    bad = [c for c in state["calls"] if c[:2] in (["pr", "merge"], ["pr", "review"])]
    assert not bad, bad


def test_propose_opens_a_pull_request_with_auto_merge_by_rebase(tmp_path, fake) -> None:
    """R4, R5: one PR from the branch into the base, auto-merge on with REBASE."""
    out = _tracker(tmp_path).propose(CHANGE)
    (pr,) = fake()["prs"]
    assert (pr["headRefName"], pr["baseRefName"]) == ("001-thing", "main")
    assert (pr["title"], pr["body"]) == ("A thing", "Why.\n")
    assert pr["autoMergeRequest"] == {"mergeMethod": "REBASE"}
    assert out == {"number": pr["number"], "url": pr["url"], "auto_merge": True, "why": None,
                   "error": None}  # fmt: skip
    _never_merges(fake())


def test_a_second_propose_updates_the_one_open(tmp_path, fake) -> None:
    """R4: the same branch never gets a second PR, and a None title leaves its text alone."""
    first = _tracker(tmp_path).propose(CHANGE)
    again = _tracker(tmp_path).propose({**CHANGE, "title": "Renamed", "body": "New.\n"})
    kept = _tracker(tmp_path).propose({**CHANGE, "title": None, "body": None})
    (pr,) = fake()["prs"]
    assert first["number"] == again["number"] == kept["number"] == pr["number"]
    assert (pr["title"], pr["body"]) == ("Renamed", "New.\n")
    _never_merges(fake())


def test_a_fork_s_pull_request_is_never_ours(tmp_path, fake) -> None:
    """R4: a PR from a fork's branch of the same name isn't updated."""
    _tracker(tmp_path).propose(CHANGE)
    theirs = fake()["prs"][0]["number"]
    fake.pr(theirs, isCrossRepository=True)
    out = _tracker(tmp_path).propose({**CHANGE, "withdraw": "dropped"})
    assert out["number"] is None and fake()["prs"][0]["state"] == "OPEN"


def test_propose_withdraws(tmp_path, fake) -> None:
    """R4: `withdraw` closes the open PR with the reason, opens none, and is safe to repeat."""
    _tracker(tmp_path).propose(CHANGE)
    out = _tracker(tmp_path).propose({**CHANGE, "withdraw": "The problem went away."})
    again = _tracker(tmp_path).propose({**CHANGE, "withdraw": "The problem went away."})
    (pr,) = fake()["prs"]
    assert pr["state"] == "CLOSED" and pr["comments"] == ["The problem went away."]
    assert out["error"] is None and again["error"] is None
    _never_merges(fake())


@pytest.mark.parametrize("call", ["list", "create"])
def test_a_failed_propose_says_why(tmp_path, fake, monkeypatch, call) -> None:
    """R4: a call GitHub refuses is `error`, never a raise."""
    monkeypatch.setenv("FAKE_GH_FAIL_PR", call)
    out = _tracker(tmp_path).propose(CHANGE)
    assert out["number"] is None and "boom" in out["error"]


def test_a_refused_auto_merge_still_proposes(tmp_path, fake) -> None:
    """R5: GitHub's refusal is `why`, and the PR is still proposed."""
    fake.set(auto_refused="Pull request is in clean status")
    out = _tracker(tmp_path).propose(CHANGE)
    assert out["error"] is None and out["number"]
    assert out["auto_merge"] is False and "clean status" in out["why"]
    _never_merges(fake())


def test_auto_merge_is_only_for_the_commit_close_pushed(tmp_path, fake) -> None:
    """R5: the commit is named, so GitHub refuses once somebody pushed another over it."""
    out = _tracker(tmp_path).propose(CHANGE)
    assert any("head=a" in call for call in fake.ran("api", "graphql"))
    fake.pr(out["number"], autoMergeRequest=None, headRefOid="theirs")
    out = _tracker(tmp_path).propose({**CHANGE, "title": None, "body": None})
    assert out["error"] is None and out["auto_merge"] is False and "head" in out["why"]
    assert fake()["prs"][0]["autoMergeRequest"] is None


@pytest.mark.parametrize("state", ["OPEN", "MERGED", "CLOSED"])
def test_proposal_reads_one_back(tmp_path, fake, state) -> None:
    """R4: a PR read back in each state, with its approvals and its checks."""
    n = _tracker(tmp_path).propose(CHANGE)["number"]
    fake.pr(
        n,
        state=state,
        headRefOid="abc",
        mergeCommit={"oid": "def"} if state == "MERGED" else None,
        latestReviews=[{"state": "APPROVED"}, {"state": "COMMENTED"}],
        statusCheckRollup=[{"status": "COMPLETED", "conclusion": "SUCCESS"}],
    )
    for ref in (n, "001-thing"):
        out = _tracker(tmp_path).proposal(ref)
        assert out["state"] == state.lower() and out["number"] == n and out["head"] == "abc"
        assert out["sha"] == ("def" if state == "MERGED" else None)
        assert (out["approvals"], out["checks"]) == (1, "passing")
        assert (out["mergeable"], out["auto_merge"], out["why"]) == ("mergeable", True, None)
    _never_merges(fake())


@pytest.mark.parametrize(
    "rollup, said",
    [
        ([], "none"),
        ([{"status": "IN_PROGRESS", "conclusion": ""}], "pending"),
        ([{"state": "PENDING"}, {"state": "SUCCESS"}], "pending"),
        ([{"state": "FAILURE"}, {"status": "QUEUED"}], "failing"),
        ([{"status": "COMPLETED", "conclusion": "SKIPPED"}, {"state": "SUCCESS"}], "passing"),
    ],
)
def test_the_checks_state(tmp_path, fake, rollup, said) -> None:
    """R4: a check run and a commit status are read alike."""
    n = _tracker(tmp_path).propose(CHANGE)["number"]
    fake.pr(n, statusCheckRollup=rollup)
    assert _tracker(tmp_path).proposal(n)["checks"] == said


def test_an_unreadable_pull_request_is_unknown(tmp_path, fake, monkeypatch) -> None:
    """R4: never closed or merged, and it says why."""
    n = _tracker(tmp_path).propose(CHANGE)["number"]
    monkeypatch.setenv("FAKE_GH_FAIL_PR", "view")
    out = _tracker(tmp_path).proposal(n)
    assert out["state"] == "unknown" and "boom" in out["why"]


# The repo the fake's settings are read from, as GitHub names it (794 R1).
REPO_NAME = "acme/reopen-drafts"


def test_proposal_of_none_says_what_the_repo_allows(tmp_path, fake, monkeypatch) -> None:
    """R4: the repo's merge settings, or `unknown` with why."""
    fake.set(allows={"squashMergeAllowed": True})
    before = len(fake()["calls"])
    out = _tracker(tmp_path).proposal(None)
    allows = {"rebase": True, "squash": True, "merge": False, "auto_merge": True,
              "delete_branch": True}  # fmt: skip
    assert out == {**allows, "repo": REPO_NAME, "signed_in": True, "why": None}
    assert len(fake()["calls"]) - before == 1, "794 R1: the name comes in the same reading"
    with monkeypatch.context() as m:
        m.setenv("FAKE_GH_FAIL_PR", "settings")
        out = _tracker(tmp_path).proposal(None)
    assert out["rebase"] is None and out["signed_in"] is None and "boom" in out["why"]
    assert out["repo"] is None, out
    monkeypatch.setenv("FAKE_GH_SIGNED_OUT", "1")
    out = _tracker(tmp_path).proposal(None)
    assert out["rebase"] is None and out["signed_in"] is False and "gh auth login" in out["why"]
    assert out["repo"] is None, out


KEYWORDS = ("close", "closes", "closed", "fix", "fixes", "fixed", "resolve", "resolves", "resolved")


def _closers(body: str) -> list[int]:
    """The issues a pull request's text closes as it merges: each number right after a closing
    keyword, whatever marks stand between the two. Read word by word, and never with the tracker's
    pattern, so a gap in that one shows here."""
    text, found = re.sub(r"</?[a-z]+( [^<>]*)?>|\\", "", body.lower()), []
    for word in re.finditer(r"[a-z]+", text):
        before = text[word.start() - 1] if word.start() else " "
        rest = text[word.end() :]
        near = rest.lstrip(" \t\r\n:*_~[(<>")
        if word.group() not in KEYWORDS or before.isalnum() or near == rest:
            continue
        for start in (
            r"#",
            r"gh-",
            r"[\w.-]+/[\w.-]+#",
            r"https?://[\w.]+/[\w.-]+/[\w.-]+/issues/",
        ):
            if said := re.match(rf"{start}(\d+)", near):
                found.append(int(said.group(1)))
    return found


PAIRED = [
    "{k} {r}", "{k}: {r}", "{k}:{r}", "{k} :  {r}", "{k}\n{r}", "{k}\n\n{r}", "> {k}\n> {r}",
    "**{k}** {r}", "**{k}:** {r}", "_{k}_ {r}", "*{k} {r}*", "{k} **{r}**", "{k} _{r}_",
    "~~{k}~~ {r}", "{k} [{r}](https://example.com)", "{k} ({r})", "{k} <{r}>", "{k} <{r}> {r}",
    "`{k} {r}`",
    "```\n{k} {r}\n```", "a stray ` and {k} {r}", "- {k} {r}, {k} {r}.", "closes/{k} {r}",
    "<b>{k}</b> {r}", "{k} <b>{r}</b>", "{k} \\[{r}\\]", "{k} \\{r}",
]  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize("ref", ["#12", "GH-12", "o/r-x.y#12", "https://github.com/o/r/issues/12"])
@pytest.mark.parametrize("shape", PAIRED)
def test_no_closing_pair_survives_defusing(shape, ref) -> None:
    """532 R1, R4: each keyword before each form of reference, in either case and through each mark
    markdown puts between them: a reader that shares nothing with the tracker finds none left, only
    backticks were added, and a second pass adds no more."""
    defused = sdlc._tracker_module("github").Tracker.defused
    for word in KEYWORDS:
        for k, r in ((word, ref), (word.title(), ref.lower()), (word.upper(), ref.upper())):
            text = f"Before. {shape.format(k=k, r=r)} after\n"
            assert 12 in _closers(text), f"the test's reader misses {text!r}"
            out = defused(text)
            assert _closers(out) == [], out
            assert out.replace("`", "") == text.replace("`", "") and defused(out) == out


ISSUE = "https://github.com/o/r/issues/12"


@pytest.mark.portable
@pytest.mark.parametrize(
    "text, sent",
    [
        ("Fixes:\n- #12", "Fixes:\n- `#12`"),
        ("Fixes:\n+ #12", "Fixes:\n+ `#12`"),
        ("Fixes:\n* #12", "Fixes:\n* `#12`"),
        ("Fixes:\n1. #12", "Fixes:\n1. `#12`"),
        ("Fixes:\n1) #12", "Fixes:\n1) `#12`"),
        ("Fixes:\r\n\r\n  - #12", "Fixes:\r\n\r\n  - `#12`"),
        ("> Fixes:\n> - #12", "> Fixes:\n> - `#12`"),
        ("Fixes:\n- 1. #12", "Fixes:\n- 1. `#12`"),
        ("fixes&nbsp;#12", "fixes&nbsp;`#12`"),
        ("fixes&#160;&#xA0;#12", "fixes&#160;&#xA0;`#12`"),
        (f"fixes [the bug]({ISSUE})", f"fixes [the bug](`{ISSUE}`)"),
        (f"fixes [the [old] bug](<{ISSUE}>)", f"fixes [the [old] bug](<`{ISSUE}`>)"),
        (f"fixes [#12]({ISSUE})", f"fixes [`#12`](`{ISSUE}`)"),
        *(
            (f"Fixes:\n{marker} {box} {ref}", f"Fixes:\n{marker} {box} `{ref}`")
            for marker in ("-", "+", "*", "1.", "1)", "> -", "> *", "  -", "  *", "- 1.", "* -")
            for box in ("[ ]", "[x]", "[X]")
            for ref in ("#12", "o/r#12", "gh-12", ISSUE)
        ),
        ("> Fixes:\r\n>\r\n> - [ ] #12", "> Fixes:\r\n>\r\n> - [ ] `#12`"),
        (f"Fixes:\n- [x]({ISSUE})", f"Fixes:\n- [x](`{ISSUE}`)"),
        (f"Fixes:\n- [ ] [the bug]({ISSUE})", f"Fixes:\n- [ ] [the bug](`{ISSUE}`)"),
    ],
)
def test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused(text, sent) -> None:
    """547: a list marker at a line start, an HTML entity and a link's text stand between a keyword
    and its reference as white space does, and a second pass still adds nothing. 556: so does a
    task list's box after the marker, and a link whose text is `x` is still a link."""
    defused = sdlc._tracker_module("github").Tracker.defused
    assert defused(text) == sent
    assert defused(sent) == sent


PROSE = [
        "see #12", "the fix for drafts", "## Fix\n\nA fixed width.\n", "prefixes #12",
        "closing #12", "fixture/repo#12", "fix #12abc", "fixes `#12`", "close it, as #12 says",
        "Fixed: 12 of them", "https://github.com/o/fix/issues/12", "",
        "the fix - #12", "a fix 1. #12", "Fix:\n1.5 #12", "Fix:\n- see #12", "fix & #12",
        "fixes [the bug](#12)", "fixes [the bug](https://example.com) in #12",
        "see\n- [ ] #12", "Fix:\n- [ ] see #12", "Fix:\n- [y] #12", "the fix [ ] #12",
        "Fix:\n" + "* " * 40 + "x",
]  # fmt: skip


@pytest.mark.portable
def test_prose_with_no_pair_is_sent_as_it_is() -> None:
    """532 R4: byte for byte, where no keyword stands right before a reference. 587: within a
    time limit, so a long run of `* ` (which a `*` marker named without its box would match in
    ways that grow fourfold per two stars) fails the case rather than hanging the gate."""
    for text, sent in zip(PROSE, _defused_in_time(PROSE), strict=True):
        assert sent == text, text


# A child Python that loads the GitHub tracker by path and prints `defused()` of each text in the
# JSON list on its stdin, a line each as it goes: a regex can't be stopped from the process
# running it, but a child can be killed, and the lines it printed say which text it was on.
DEFUSE = (
    "import importlib.util, json, sys\n"
    "spec = importlib.util.spec_from_file_location('github_tracker', sys.argv[1])\n"
    "mod = importlib.util.module_from_spec(spec)\n"
    "spec.loader.exec_module(mod)\n"
    "for text in json.load(sys.stdin):\n"
    "    print(json.dumps(mod.Tracker.defused(text)), flush=True)\n"
)


def _defused_in_time(texts: list[str], seconds: float = 30) -> list[str]:
    """`Tracker.defused()` of each of `texts`, run in one child killed after `seconds`, which
    fails the test naming the text it was on."""
    path = ROOT / "scripts" / "trackers" / "github.py"
    try:
        done = subprocess.run(
            [sys.executable, "-c", DEFUSE, str(path)], input=json.dumps(texts),
            capture_output=True, text=True, encoding="utf-8", timeout=seconds,
        )  # fmt: skip
    except subprocess.TimeoutExpired as e:
        said = e.stdout or ""
        said = said.decode("utf-8", "replace") if isinstance(said, bytes) else said
        text = texts[min(len(said.splitlines()), len(texts) - 1)]
        pytest.fail(f"defused() took over {seconds}s on {text[:40]!r}…")
    assert done.returncode == 0, done.stderr
    return [json.loads(line) for line in done.stdout.splitlines()]


def test_the_plugin_never_names_a_merge_or_a_review() -> None:
    """R5, R6: no script calls `gh pr merge` or `gh pr review`, and none but the GitHub tracker
    calls `gh` at all. 537 R2: the reviews endpoint is named by the tracker's `review()` and
    `reviewed()` alone, written to by `review()` alone, and `review()` is called by
    `post-review`'s function alone, so nothing else in the plugin reviews a pull request."""
    calls: dict[str, list[list[str]]] = {}
    trees = _script_trees()
    for path, tree in trees:
        for node in ast.walk(tree):
            words = getattr(node, "elts", None) or getattr(node, "args", None)
            if isinstance(words, list) and words:
                said = [w.value for w in words[:2] if isinstance(w, ast.Constant)]
                calls.setdefault(path.name, []).append(said)
    for name, said in calls.items():
        assert ["pr", "merge"] not in said and ["pr", "review"] not in said, name
        if name != "github.py":
            assert not [s for s in said if s[:1] == ["gh"]], f"{name} calls gh"
    named, written, called = set(), set(), set()
    for name, function, body in _script_functions(trees):
        texts = [n.value for n in ast.walk(body) if isinstance(n, ast.Constant)]
        texts = [t for t in texts if isinstance(t, str) and t != ast.get_docstring(body, False)]
        if any("/reviews" in t or "PullRequestReview" in t for t in texts):
            named.add((name, function))
            if {"--method", "--input", "-X", "-f", "-F"} & set(texts):
                written.add((name, function))
        if any(isinstance(n, ast.Attribute) and n.attr == "review" for n in ast.walk(body)):
            called.add((name, function))
    assert named == {("github.py", "review"), ("github.py", "reviewed")}, named
    assert written == {("github.py", "review")}, written
    assert called == {("pull_review.py", "review_post")}, called


def _script_trees() -> list[tuple[Path, ast.Module]]:
    """Every script, with its tree, each parsed once (670 R13)."""
    paths = [*(ROOT / "scripts").rglob("*.py"), *(ROOT / "plugins").rglob("scripts/*.py")]
    return [(path, ast.parse(path.read_text(encoding="utf-8"))) for path in paths]


def _script_functions(trees: list[tuple[Path, ast.Module]]):
    """Every function and method of every script, as (file, name, its tree)."""
    for path, tree in trees:
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                yield path.name, node.name, node


# ---------------------------------------------------------------- phase 3: proposing


ENTRY = """## [{id}] [nit] {title}

A nit held to close.

Theme: docs
Paths: docs/a.md
Cost: S
Value: low
Raised by: 000-earlier (correctness)
"""


@pytest.fixture
def remote(tmp_path, monkeypatch) -> Path:
    """The bare repo the fake `gh` reads an open pull request's head from."""
    monkeypatch.setenv("FAKE_GH_REMOTE", str(_bare(tmp_path)))
    return _bare(tmp_path)


def _shipped(
    root: Path, slug: str = "thing", held: str = "", closes: str = "", fixes: str = ""
) -> tuple[Path, str]:
    """A change opened in its worktree, shipped and committed there, as /sdlc:ship leaves it, with
    `held` in its entries.md, and `closes` and `fixes` on its intent."""
    assert sdlc.cmd_new(root, slug, 1, None, worktree=True) == 0
    branch = next(b for _, b in sdlc.worktrees(root) if b.endswith(f"-{slug}"))
    tree = root / ".claude" / "worktrees" / branch
    folder = tree / ".sdlc" / "work" / branch
    text = intents.written((folder / "intent.md").read_text(encoding="utf-8"))
    text = text.replace("impact:\n", "impact: none\n", 1)
    if closes:
        text = text.replace("origin:", f"closes: {closes}\norigin:", 1)
    if fixes:
        text = text.replace("origin:", f"fixes: {fixes}\norigin:", 1)
    (folder / "intent.md").write_text(text, encoding="utf-8")
    if held:
        (folder / "entries.md").write_text(f"# Entries\n\n{held}", encoding="utf-8")
    assert sdlc.cmd_ship(root, branch[:3]) == 0
    (tree / f"{slug}.txt").write_text("the change\n", encoding="utf-8")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", f"ship {branch}")
    return tree, branch


def _close(root: Path, ident: str, capsys, monkeypatch, **flags) -> tuple[int, dict]:
    monkeypatch.chdir(root)
    capsys.readouterr()
    code = sdlc.closing.cmd_close(root, ident, **flags)
    return code, json.loads(capsys.readouterr().out)


def _yes(root: Path, ident: str, capsys, monkeypatch, **flags) -> tuple[int, dict]:
    """A close as the skill runs it: `--check`, then the run, given what its question named."""
    _, shown = _close(root, ident, capsys, monkeypatch, check_only=True, **flags)
    named = {"approved": shown["approves"]} if shown.get("approves") else {}
    return _close(root, ident, capsys, monkeypatch, **flags, **named)


def _refs(repo: Path) -> str:
    return _git(repo, "for-each-ref", "--format=%(refname) %(objectname)")


def _record(root: Path) -> dict:
    path = root / ".git" / "sdlc-proposals.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def _line(repo: Path, ref: str) -> list[str]:
    return _git(repo, "log", "--first-parent", "--format=%s", ref).splitlines()


def test_the_first_run_proposes_the_change(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R7: the change's commit then its `Close` on its own remote branch, the folder gone, the
    register edited, the base branch where it was, one PR with auto-merge, and the record."""
    root = _repo(tmp_path)
    _, branch = _shipped(root, held=ENTRY.format(id="2026-12-01-1", title="Held"))
    before, tip = _git(remote, "rev-parse", "main"), _git(root, "rev-parse", branch)
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and out["state"] == "proposed", out
    assert _line(remote, branch) == [f"Close {branch}", f"ship {branch}", "init"]
    assert _git(remote, "rev-parse", "main") == before == _git(root, "rev-parse", "main")
    files = _git(remote, "ls-tree", "-r", "--name-only", branch).splitlines()
    assert "thing.txt" in files and not [f for f in files if branch in f]
    register = _git(remote, "show", f"{branch}:.sdlc/work/inbox.md")
    assert register.startswith("# Register") and "[2026-12-01-1] [nit] Held" in register
    (pr,) = fake()["prs"]
    assert out["pr"]["url"] == pr["url"] and pr["autoMergeRequest"] == {"mergeMethod": "REBASE"}
    # The branch here stays at the change's own commit, so its folder is still found.
    assert _git(root, "rev-parse", branch) == tip
    entry = _record(root)[branch]
    assert entry["number"] == pr["number"] and entry["commit"] == tip and entry["commits"] == 1
    assert entry["pushed"] == entry["close"] == _git(remote, "rev-parse", branch)
    assert _git(root, "rev-parse", f"refs/sdlc/proposed/{branch}") == entry["close"]
    assert _git(root, "status", "--porcelain") == ""


def test_its_close_commit_says_what_a_local_one_does(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R8: every trailer a local close writes for the same change, then how it lands and how many
    commits it has; and never a sha in its body, which GitHub rewrites."""
    root = _repo(tmp_path)
    _, branch = _shipped(root)
    _close(root, "001", capsys, monkeypatch)
    message = _git(remote, "show", "-s", "--format=%B", branch)
    local = tmp_path / "local"
    local.mkdir()
    twin = _repo(local, GITHUB + "[git]\npush = []\n")
    fake.set(issues=[], prs=[])
    _shipped(twin)
    code, _ = _close(twin, "001", capsys, monkeypatch)
    ours = _git(twin, "show", "-s", "--format=%B", "main")
    assert code == 0

    def keys(text: str) -> list[str]:
        return [ln.partition(":")[0] for ln in text.splitlines() if ln.startswith("Sdlc-")]

    assert keys(message) == [*keys(ours), "Sdlc-LandedVia"]
    read = sdlc.metrics.parse_trailers(message)
    assert read["landedvia"] == {"way": "pr", "commits": 1}
    assert read["base"] == _git(root, "rev-parse", "main")
    body = message.split("Sdlc-")[0]
    assert (
        "in the commit before it" in body and _git(root, "rev-parse", "--short", branch) not in body
    )


def test_the_pull_request_says_what_check_showed(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R9: the text sent is the text `--check` printed: the issues it closes, the intent, and the
    review's findings, naming no agent."""
    root = _repo(tmp_path)
    fake.set(issues=[])
    tree, branch = _shipped(root, closes="[41, 42]")
    found = tree / ".sdlc" / "work" / branch / "findings.md"
    found.write_text(
        "# Findings\n\n## F1. [nit] [correctness] The name misleads\n\nEvidence: a.py:1\n"
        "Class: only here\nDisposition: fixed\n",
        encoding="utf-8",
    )
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "--amend", "--no-edit")
    _, shown = _close(root, "001", capsys, monkeypatch, check_only=True)
    code, _ = _close(root, "001", capsys, monkeypatch)
    (pr,) = fake()["prs"]
    assert code == 0 and (pr["title"], pr["body"]) == (shown["pr"]["title"], shown["pr"]["body"])
    assert pr["title"] and not pr["title"].startswith("001")
    assert pr["body"].splitlines()[:3] == ["Closes #1", "Closes #41", "Closes #42"]
    assert "Stage 1:" not in pr["body"], "the template's note is for the file's readers"
    assert "## Problem" in pr["body"] and "F1 (" in pr["body"] and "fixed" in pr["body"]
    said = (pr["title"] + pr["body"] + _git(remote, "log", "--format=%B", branch)).lower()
    assert "claude" not in said and "co-authored" not in said and "generated with" not in said


def _filed(fake, *numbers: int) -> None:
    """Issues somebody else filed, open."""
    made = [{"number": n, "title": "Theirs", "url": f"https://github.com/o/r/issues/{n}",
             "state": "OPEN", "labels": [], "body": "", "comments": [], "reason": None,
             "assignees": [], "blockedBy": []} for n in numbers]  # fmt: skip
    fake.set(issues=[*fake()["issues"], *made])


def _says(tree: Path, branch: str, file: str, text: str) -> None:
    """`text` added to a file of the shipped change's folder, in its one commit."""
    path = tree / ".sdlc" / "work" / branch / file
    held = path.read_text(encoding="utf-8") if path.exists() else ""
    path.write_text(held + text, encoding="utf-8")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "--amend", "--no-edit")


def _states(fake) -> dict[int, str]:
    return {i["number"]: i["state"] for i in fake()["issues"]}


@pytest.mark.parametrize(
    "file, text",
    [
        ("intent.md", "\nThis fixes #12, and\n**closes:** o/r#12.\n"),
        ("findings.md", "# Findings\n\n## F1. [nit] [correctness] It says it fixes #12\n\n"
                        "Evidence: a.py:1\nClass: only here\nDisposition: fixed\n"),
    ],
)  # fmt: skip
def test_the_prose_closes_nothing(tmp_path, fake, remote, capsys, monkeypatch, file, text) -> None:
    """532 R2: an intent, or a finding's title, that says "fixes #12" with nothing on `closes:`: the
    merge closes the change's own issue and leaves 12 open; the person's file is as written."""
    root = _repo(tmp_path)
    tree, branch = _shipped(root)
    _filed(fake, 12)
    _says(tree, branch, file, text)
    assert _yes(root, "001", capsys, monkeypatch)[0] == 0
    _merge(tmp_path, remote, fake, branch)
    assert _states(fake) == {1: "CLOSED", 12: "OPEN"}
    body = fake()["prs"][0]["body"]
    assert "fixes `#12`" in body and body.startswith("Closes #1\n")
    assert "fixes #12" in _git(remote, "show", f"main~1:.sdlc/work/{branch}/{file}")


def test_what_the_change_closes_still_closes(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """532 R3: its own number and each on its `closes:` line head the text as before, the prose
    naming the same ones or not."""
    root = _repo(tmp_path)
    tree, branch = _shipped(root, closes="[41, 42]")
    _filed(fake, 41, 42, 43)
    _says(tree, branch, "intent.md", "\nIt closes #1 and fixes #41, not that it fixed #43.\n")
    assert _yes(root, "001", capsys, monkeypatch)[0] == 0
    body = fake()["prs"][0]["body"]
    assert body.splitlines()[:3] == ["Closes #1", "Closes #41", "Closes #42"]
    _merge(tmp_path, remote, fake, branch)
    assert _states(fake) == {1: "CLOSED", 41: "CLOSED", 42: "CLOSED", 43: "OPEN"}


def test_a_body_over_github_s_limit_is_cut() -> None:
    """R9: cut by line under the limit, an open fence closed, naming the folder with the rest."""
    body = "Closes #1\n\n```\n" + "a long line of code\n" * 5000
    cut = sdlc.closing._fitted(body, ".sdlc/work/001-thing")
    assert len(cut) <= sdlc.ISSUE_LIMIT < len(body)
    assert cut.startswith("Closes #1\n") and "`.sdlc/work/001-thing/`" in cut
    assert cut.count("```") == 2
    assert sdlc.closing._fitted("short\n", "x") == "short\n"


def _refused(root, capsys, monkeypatch, fake, *said: str) -> dict:
    """R10: a run refuses with each of `said`, and neither the remote nor the record changed."""
    bare = root.parent / "github.com" / "o" / "r.git"
    before = _refs(bare) if bare.exists() else ""
    for flags in ({"check_only": True}, {}):
        code, out = _close(root, "001", capsys, monkeypatch, **flags)
        told = " ".join(out["refusals"])
        assert code == 1 and all(s in told for s in said), (flags, out)
    assert (_refs(bare) if bare.exists() else "") == before
    assert _record(root) == {} and fake()["prs"] == []
    return out


def test_a_tracker_with_no_pull_requests_is_named(tmp_path, fake, capsys, monkeypatch) -> None:
    """R6: the `command` tracker has neither method: refused before any write, by name."""
    config = '[archive]\ntarget = "command"\ncommand = "true"\n[git]\nland = "pr"\n'
    root = _repo(tmp_path, config)
    _shipped(root)
    _refused(root, capsys, monkeypatch, fake, "'command'", "opens pull requests")


def test_numbers_from_elsewhere_are_refused(tmp_path, fake, capsys, monkeypatch) -> None:
    """R10: a tracker that doesn't number changes, and a change numbered before GitHub did, whose
    `Closes #1` would close somebody else's issue."""
    root = _repo(tmp_path)
    _shipped(root)
    with monkeypatch.context() as m:
        m.setattr(sdlc._tracker_module("github").Tracker, "numbers", False)
        _refused(root, capsys, monkeypatch, fake, "numbered by GitHub")
    (issue,) = fake()["issues"]
    fake.set(issues=[{**issue, "body": "Somebody else's.", "labels": []}])
    _refused(root, capsys, monkeypatch, fake, "wasn't numbered from a GitHub issue")


def test_no_remote_is_refused(tmp_path, fake, capsys, monkeypatch) -> None:
    """R10: `release.remote` names no remote here."""
    root = _repo(tmp_path, PR + '[release]\nremote = "upstream"\n')
    _shipped(root)
    _refused(root, capsys, monkeypatch, fake, "no remote 'upstream'")


def test_a_pr_close_with_github_unreachable_refuses_with_the_archive_refusal(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """666 R5: no `gh` found on this process's PATH refuses as a local close does, before anything
    is pushed, proposed or recorded."""
    root = _repo(tmp_path)
    _shipped(root)
    which = shutil.which
    monkeypatch.setattr(
        shutil, "which", lambda cmd, *a, **k: None if cmd == "gh" else which(cmd, *a, **k)
    )
    out = _refused(root, capsys, monkeypatch, fake, "archive: gh isn't installed", "close again")
    assert "kept_because" not in out["archive"], out


def test_a_repo_without_rebase_merge_is_refused(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R10: the repo's settings, and settings that can't be read, never guessed."""
    root = _repo(tmp_path)
    _shipped(root)
    fake.set(allows={"rebaseMergeAllowed": False})
    _refused(root, capsys, monkeypatch, fake, "Allow rebase merging")
    monkeypatch.setenv("FAKE_GH_FAIL_PR", "settings")
    _refused(root, capsys, monkeypatch, fake, "couldn't read how origin merges")


def test_commits_only_the_local_base_has_are_refused(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R10: each is listed, with both ways on, and never a rebase."""
    root = _repo(tmp_path)
    _shipped(root)
    _git(root, "commit", "-q", "--allow-empty", "-m", "File 2026-12-01-1")
    out = _refused(root, capsys, monkeypatch, fake, "File 2026-12-01-1", "/sdlc:publish",
                   "git reset --keep origin/main")  # fmt: skip
    assert "rebase" not in " ".join(out["refusals"])


def test_another_change_s_open_deploy_is_refused(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R10: a deploy still open holds every landing."""
    root = _repo(tmp_path)
    _shipped(root)
    sdlc._write_deploy_record(root, "000-earlier", {"state": "stopped", "command": "x", "exit": 1})
    _refused(root, capsys, monkeypatch, fake, "000-earlier")


def test_the_refusals_a_local_close_has_still_hold(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R10: a dirty worktree and main checkout, another change's commits, a missing artifact and a
    register that can't be written."""
    root = _repo(tmp_path)
    tree, branch = _shipped(root)
    (tree / "stray.txt").write_text("x\n", encoding="utf-8")
    (root / ".gitignore").write_text(".claude/worktrees/\nmore\n", encoding="utf-8")
    _refused(root, capsys, monkeypatch, fake, "uncommitted or untracked", "uncommitted changes")
    (tree / "stray.txt").unlink()
    _git(root, "checkout", "-q", "--", ".gitignore")
    folder = tree / ".sdlc" / "work"
    (folder / "002-other").mkdir()
    (folder / "002-other" / "intent.md").write_text("x\n", encoding="utf-8")
    (folder / branch / "entries.md").write_text("not an entry\n", encoding="utf-8")
    intent = folder / branch / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace("origin: self\n", ""))
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "more")
    _refused(root, capsys, monkeypatch, fake, "carries another change's commits (002-other)",
             "register:", "origin")  # fmt: skip


def test_an_unshipped_change_is_refused(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R10: not shipped."""
    root = _repo(tmp_path)
    assert sdlc.cmd_new(root, "thing", 1, None, worktree=True) == 0
    _refused(root, capsys, monkeypatch, fake, "isn't shipped")


def _teammate(tmp_path: Path, bare: Path, name: str = "theirs") -> Path:
    """Another clone of the remote, whose commits are somebody else's."""
    clone = tmp_path / name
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


def test_a_held_id_the_base_gives_away_is_filed_under_the_next(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R11: a teammate landed `-1` and `-3` first, so this change's own `-1` takes the day's next
    free id, its other entry's mention of it follows, and the report and the commit say both ids.
    `register_plan()` alone, the backend's plan the rename sits above, still refuses the clash."""
    root = _repo(tmp_path)
    first = ENTRY.format(id="2026-12-01-1", title="Mine")
    second = ENTRY.format(id="2026-12-01-2", title="After it").replace(
        "A nit held to close.", "Follows 2026-12-01-1, not 2026-12-01-10."
    )
    _, branch = _shipped(root, held=first + "\n" + second)
    theirs = "".join(ENTRY.format(id=f"2026-12-01-{n}", title="Theirs") + "\n" for n in (1, 3))
    clone = _teammate(tmp_path, remote)
    _push_theirs(clone, "main", {".sdlc/work/inbox.md": f"# Register\n\n{theirs}"}, "File")
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and out["renumbered"] == {"2026-12-01-1": "2026-12-01-4"}, out
    register = _git(remote, "show", f"{branch}:.sdlc/work/inbox.md")
    heads = [ln for ln in register.splitlines() if ln.startswith("## ")]
    assert heads == [
        "## [2026-12-01-1] [nit] Theirs",
        "## [2026-12-01-3] [nit] Theirs",
        "## [2026-12-01-4] [nit] Mine",
        "## [2026-12-01-2] [nit] After it",
    ]
    assert "Follows 2026-12-01-4, not 2026-12-01-10." in register
    message = _git(remote, "show", "-s", "--format=%B", branch)
    assert "Filed 2026-12-01-1 as 2026-12-01-4" in message
    held = sdlc.held_entries(first)
    base = tmp_path / "base"
    (base / ".sdlc" / "work").mkdir(parents=True)
    (base / ".sdlc" / "work" / "inbox.md").write_text(f"# Register\n\n{theirs}", "utf-8")
    plan = sdlc.closing.register_plan(base, "", held)
    assert plan["refusals"] and "give the held entry a new id" in plan["refusals"][0]


def test_two_clashes_take_two_ids(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R11: each clash gets an id of its own."""
    root = _repo(tmp_path)
    held = "\n".join(ENTRY.format(id=f"2026-12-01-{n}", title=f"Mine {n}") for n in (1, 2))
    _shipped(root, held=held)
    theirs = "".join(ENTRY.format(id=f"2026-12-01-{n}", title="Theirs") + "\n" for n in (1, 2))
    clone = _teammate(tmp_path, remote)
    _push_theirs(clone, "main", {".sdlc/work/inbox.md": f"# Register\n\n{theirs}"}, "File")
    _, out = _close(root, "001", capsys, monkeypatch)
    assert out["renumbered"] == {"2026-12-01-1": "2026-12-01-3", "2026-12-01-2": "2026-12-01-4"}


def test_the_forced_push_reaches_a_change_s_own_branch_only(tmp_path) -> None:
    """R12: the base branch and a name that isn't a change's are refused before git runs, and a
    lease that names another commit, or none where there is one, is refused by the remote."""
    root = _repo(tmp_path)
    head = _git(root, "rev-parse", "main")
    push = sdlc.closing._push_change
    _git(root, "commit", "-q", "--allow-empty", "-m", "next")
    new = _git(root, "rev-parse", "main")
    for name in ("main", "feature", "HEAD", "001_thing"):
        assert "isn't a change's own branch" in push(root, "origin", name, new, None, "main")
    assert "own branch" in push(root, "origin", "001-main", new, None, "001-main")
    assert push(root, "origin", "001-thing", head, None, "main") is None
    assert push(root, "origin", "001-thing", new, None, "main") is not None
    assert push(root, "origin", "001-thing", new, new, "main") is not None
    assert _git(_bare(tmp_path), "rev-parse", "001-thing") == head
    assert push(root, "origin", "001-thing", new, head, "main") is None
    assert _refs(_bare(tmp_path)).splitlines() == [
        f"refs/heads/001-thing {new}",
        f"refs/heads/main {head}",
    ]


def test_a_commit_close_didn_t_push_is_never_overwritten(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R13: found before the push, on a branch never proposed and on one waiting, it is listed, and
    nothing is pushed."""
    root = _repo(tmp_path)
    _, branch = _shipped(root)
    clone = _teammate(tmp_path, remote)
    _git(clone, "push", "-q", "origin", f"origin/main:refs/heads/{branch}")
    theirs = _push_theirs(clone, branch, {"fix.txt": "x\n"}, "Their fixup")
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 1 and "Their fixup" in " ".join(out["refusals"])
    assert _git(remote, "rev-parse", branch) == theirs and _record(root) == {}
    _git(clone, "push", "-q", "origin", f":{branch}")
    assert _close(root, "001", capsys, monkeypatch)[0] == 0
    # On a waiting one, plain commits are asked about instead (533); a rewritten branch never is.
    _git(clone, "fetch", "-q", "origin")
    _git(clone, "checkout", "-q", "-B", "work", f"origin/{branch}")
    _git(clone, "commit", "-q", "--amend", "-m", "A second fixup")
    _git(clone, "push", "-q", "--force", "origin", f"work:{branch}")
    theirs = _git(clone, "rev-parse", "work")
    for flags in ({"check_only": True}, {}):
        code, out = _close(root, "001", capsys, monkeypatch, **flags)
        assert code == 1 and "never overwrites" in " ".join(out["refusals"])
    assert "A second fixup" in " ".join(out["refusals"])
    assert _git(remote, "rev-parse", branch) == theirs


def test_a_commit_that_arrives_before_the_push_is_refused_by_the_lease(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R13: one pushed between the read and the push: the lease refuses it, and it is listed."""
    root = _repo(tmp_path)
    _, branch = _shipped(root)
    clone = _teammate(tmp_path, remote)
    push, theirs = sdlc.closing._push_change, []

    def late(*args):
        _git(clone, "push", "-q", "origin", f"origin/main:refs/heads/{branch}")
        theirs.append(_push_theirs(clone, branch, {"fix.txt": "x\n"}, "Just in time"))
        return push(*args)

    monkeypatch.setattr(sdlc.closing, "_push_change", late)
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 1 and "Just in time" in " ".join(out["refusals"]), out
    assert _git(remote, "rev-parse", branch) == theirs[0] and fake()["prs"] == []


CREDIT = [
    ("Fix it", [("Ana", "ana@x.org")], "Fix it\n\nCo-authored-by: Ana <ana@x.org>\n"),
    # One paragraph that looks like a trailer is the subject.
    ("fix: it", [("Ana", "ana@x.org")], "fix: it\n\nCo-authored-by: Ana <ana@x.org>\n"),
    ("Fix it\n\nWhy: not.\nMore of it.\n", [("Ana", "ana@x.org")],
     "Fix it\n\nWhy: not.\nMore of it.\n\nCo-authored-by: Ana <ana@x.org>\n"),
    ("Fix it\n\nWhy.\n\nSdlc-Landed: by=person\n", [("Ana", "ana@x.org"), ("Bo", "bo@x.org")],
     "Fix it\n\nWhy.\n\nSdlc-Landed: by=person\nCo-authored-by: Ana <ana@x.org>\n"
     "Co-authored-by: Bo <bo@x.org>\n"),
    # Once by email, whatever its case or the name beside it.
    ("Fix it", [("Ana", "ana@x.org"), ("Ana M", "ANA@x.org")],
     "Fix it\n\nCo-authored-by: Ana <ana@x.org>\n"),
    ("Fix it\n\nCo-Authored-By: Ana <Ana@X.org>\n", [("Ana", "ana@x.org")], None),
    ("Fix it\n", [("Me again", "ME@x.org")], None),
    ("Fix it\n", [], None),
]  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize("message, authors, said", CREDIT)
def test_each_author_is_credited_once(message, authors, said) -> None:
    """533 R7: a line each, in the message's own trailer block or a new one, and never for the
    change's own author or one the message credits already, when it stays as it is."""
    out = sdlc.land_change._credited(message, "me@x.org", authors)
    assert out == (message if said is None else said)
    assert sdlc.land_change._credited(out, "me@x.org", authors) == out, "twice is once"


@pytest.mark.portable
@pytest.mark.parametrize(
    "name, email",
    [
        ("Claude", "noreply@anthropic.com"),
        ("Claude", "NoReply@Anthropic.com"),
        ("dependabot[bot]", "bot@x.org"),
        ("Fixer", "123+some-fixer[Bot]@users.noreply.github.com"),
        ("Cursor Agent", "cursoragent@cursor.com"),
    ],
)
def test_no_credit_names_an_agent(name, email) -> None:
    """533 R8: each kind of agent gets no line, a person beside it does, and so does a person who
    shares its name."""
    credited = sdlc.land_change._credited
    assert credited("Fix it\n", "me@x.org", [(name, email)]) == "Fix it\n"
    people = [(name, email), ("Claude", "claude@x.org")]
    assert credited("Fix it\n", "me@x.org", people) == (
        "Fix it\n\nCo-authored-by: Claude <claude@x.org>\n"
    )


class Stopped(Exception):
    """A close killed part way."""


# Each stop, killed before or after it, but before `_push_change`, which equals after `_save`:
# nothing is written between the two.
@pytest.mark.parametrize(
    "stop, before",
    [
        ("_save", True),
        ("_save", False),
        ("_push_change", False),
        ("_tell_github", True),
        ("_tell_github", False),
    ],
)
def test_a_rerun_resumes_from_any_stop(
    tmp_path, fake, remote, capsys, monkeypatch, stop, before
) -> None:
    """R14: a close killed before or after the commit's record, the push, and the pull request
    leaves, once run again, one PR, one `Close` commit and one filed entry; and a `Close` already
    made is the one that goes, never made and pushed a second time."""
    root = _repo(tmp_path)
    _, branch = _shipped(root, held=ENTRY.format(id="2026-12-01-1", title="Held"))
    whole = getattr(_owner(stop), stop)

    def killed(*args, **more):
        if not before:
            whole(*args, **more)
        raise Stopped

    with monkeypatch.context() as m:
        m.setattr(_owner(stop), stop, killed)
        m.setenv("GIT_COMMITTER_DATE", "2026-12-01T10:00:00+00:00")  # the rerun's clock is later
        with pytest.raises(Stopped):
            _close(root, "001", capsys, monkeypatch)
    made = _record(root).get(branch, {}).get("close")
    _once(root, remote, branch, fake, _close(root, "001", capsys, monkeypatch))
    assert made in (None, _record(root)[branch]["close"])


def _once(root: Path, remote: Path, branch: str, fake, ran: tuple[int, dict]) -> None:
    code, out = ran
    assert code == 0 and out["state"] == "proposed", out
    assert len([p for p in fake()["prs"] if p["state"] == "OPEN"]) == len(fake()["prs"]) == 1
    assert _line(remote, branch).count(f"Close {branch}") == 1
    register = _git(remote, "show", f"{branch}:.sdlc/work/inbox.md")
    assert register.count("[2026-12-01-1]") == 1
    entry = _record(root)[branch]
    assert entry["number"] == fake()["prs"][0]["number"]
    assert entry["pushed"] == entry["close"] == _git(remote, "rev-parse", branch)


@pytest.mark.parametrize("merged", [False, True])
def test_a_rerun_after_the_pull_request_went_unrecorded(
    tmp_path, fake, remote, capsys, monkeypatch, merged
) -> None:
    """R14: stopped after GitHub opened the PR and before the record held its number, whether or
    not GitHub has merged it since: the rerun goes on with that PR, never a second."""
    root = _repo(tmp_path)
    _, branch = _shipped(root, held=ENTRY.format(id="2026-12-01-1", title="Held"))
    save = sdlc.closing._save

    def killed(c, **more):
        if "number" in more:
            raise Stopped
        return save(c, **more)

    with monkeypatch.context() as m:
        m.setattr(sdlc.closing, "_save", killed)
        with pytest.raises(Stopped):
            _close(root, "001", capsys, monkeypatch)
    assert "number" not in _record(root)[branch] and len(fake()["prs"]) == 1
    if merged:
        _merge(tmp_path, remote, fake, branch)
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and "remove worktree" in out["done"] and len(fake()["prs"]) == 1, out
        return
    _once(root, remote, branch, fake, _close(root, "001", capsys, monkeypatch))


@pytest.mark.parametrize("what", ["push", "list", "create"])
def test_a_failed_push_or_call_is_reported_and_loses_nothing(
    tmp_path, fake, remote, capsys, monkeypatch, what
) -> None:
    """R14: exit 1, saying what was done, and a rerun once it works finishes the job."""
    root = _repo(tmp_path)
    _, branch = _shipped(root, held=ENTRY.format(id="2026-12-01-1", title="Held"))
    hook = remote / "hooks" / "pre-receive"
    with monkeypatch.context() as m:
        if what == "push":
            hook.write_text("#!/bin/sh\necho no thanks >&2\nexit 1\n", encoding="utf-8")
            hook.chmod(0o755)
        else:
            m.setenv("FAKE_GH_FAIL_PR", what)
        code, out = _close(root, "001", capsys, monkeypatch)
    said = " ".join(out["refusals"])
    assert code == 1 and "Nothing is lost" in said, out
    assert ("no thanks" if what == "push" else "boom") in said
    assert out["done"] == (["commit"] if what == "push" else ["commit", "push branch"])
    hook.unlink(missing_ok=True)
    _once(root, remote, branch, fake, _close(root, "001", capsys, monkeypatch))


# ---------------------------------------------------------------- phase 4: waiting to landed


def _merge(tmp_path: Path, bare: Path, fake, branch: str, how: str = "rebase") -> str:
    """Merge `branch`'s pull request into the remote's main as GitHub does, each commit made again
    under its own committer and clock; the commit GitHub names as the merge."""
    clone = tmp_path / "github"
    if not clone.exists():
        _git(tmp_path, "clone", "-q", str(bare), str(clone))
    _git(clone, "fetch", "-q", "origin")
    _git(clone, "checkout", "-q", "-B", "main", "origin/main")
    env = {**os.environ, "GIT_COMMITTER_NAME": "GitHub", "GIT_COMMITTER_EMAIL": "g@example.com",
           "GIT_COMMITTER_DATE": "2027-01-05T09:00:00+00:00"}  # fmt: skip

    def run(*args: str) -> None:
        subprocess.run(["git", "-C", str(clone), *args], check=True, env=env, capture_output=True)

    head = _git(clone, "rev-parse", f"origin/{branch}")
    if how == "rebase":
        for sha in _git(clone, "rev-list", "--reverse", f"main..{head}").splitlines():
            run("cherry-pick", "--allow-empty", sha)
    elif how == "squash":
        run("merge", "--squash", "-q", head)
        run("commit", "-q", "-m", f"{branch} (#1)")
    else:
        run("merge", "-q", "--no-ff", "-m", f"Merge {branch}", head)
    _git(clone, "push", "-q", "origin", "main")
    sha = _git(clone, "rev-parse", "main")
    prs = fake()["prs"]
    pr = next(p for p in prs if p["headRefName"] == branch and p["state"] == "OPEN")
    fake.pr(pr["number"], state="MERGED", headRefOid=head, mergeCommit={"oid": sha})
    # Each issue its body closes, as GitHub acts on it, wherever in the text it says so.
    issues = fake()["issues"]
    for issue in issues:
        if issue["number"] in _closers(pr["body"]):
            issue["state"] = "CLOSED"
    fake.set(issues=issues)
    return sha


def _proposed(root, capsys, monkeypatch, slug: str = "thing", **more) -> tuple[Path, str]:
    """A change shipped and proposed."""
    tree, branch = _shipped(root, slug, **more)
    code, out = _yes(root, branch[:3], capsys, monkeypatch)
    assert code == 0 and out["state"] == "proposed", out
    return tree, branch


PR_CHECKS = PR + 'pr_checks = ["check", "lint"]\n'


def test_close_check_reads_each_named_check_on_the_pushed_head(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """708 R6: where the base names `pr_checks`, `close --check` on a proposed change says each
    named check's state and the gate: a check run and a status of one name both read, a missing
    one never passing, and a head that moved since close pushed `unknown`."""
    root = _repo(tmp_path, PR_CHECKS)
    _, branch = _proposed(root, capsys, monkeypatch)
    (pr,) = fake()["prs"]
    run = {
        "__typename": "CheckRun",
        "name": "check",
        "status": "COMPLETED",
        "conclusion": "SUCCESS",
    }
    fake.pr(pr["number"], statusCheckRollup=[run])
    _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
    assert out["pr_checks"] == {"check": "passing", "lint": "missing"}, out
    assert out["pr_gate"] == "waiting"
    lint = {
        "__typename": "CheckRun",
        "name": "lint",
        "status": "COMPLETED",
        "conclusion": "SUCCESS",
    }
    status = {"__typename": "StatusContext", "context": "check", "state": "FAILURE"}
    fake.pr(pr["number"], statusCheckRollup=[run, lint, status])
    _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
    assert (out["pr_checks"], out["pr_gate"]) == ({"check": "failing", "lint": "passing"}, "red")
    fake.pr(pr["number"], statusCheckRollup=[run, lint])
    _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
    assert out["pr_gate"] == "passed", out
    monkeypatch.setenv("FAKE_GH_FAIL_PR", "view")
    code, out = _close(root, "001", capsys, monkeypatch, check_only=True)
    assert code == 1 and "couldn't read pull request" in out["refusals"][0], out
    assert "pr_gate" not in out, out
    monkeypatch.delenv("FAKE_GH_FAIL_PR")
    entry = _record(root)[branch]
    entry["pushed"] = "0" * 40
    (root / ".git" / "sdlc-proposals.json").write_text(json.dumps({branch: entry}), "utf-8")
    _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
    assert (out["pr_checks"], out["pr_gate"]) == (
        {"check": "unknown", "lint": "unknown"},
        "waiting",
    ), out


def test_close_check_says_no_named_checks_when_the_base_names_none(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """708 R6: with `pr_checks` unset, close's report is as it was."""
    root = _repo(tmp_path)
    _proposed(root, capsys, monkeypatch)
    _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
    assert "pr_checks" not in out and "pr_gate" not in out, out


def test_an_open_pull_request_waits(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R15: exit 0, `proposed`, with the approvals, the checks and auto-merge said and nothing
    refused; nothing is pushed or committed."""
    root = _repo(tmp_path)
    _, branch = _proposed(root, capsys, monkeypatch)
    n = fake()["prs"][0]["number"]
    fake.pr(n, latestReviews=[{"state": "APPROVED"}], statusCheckRollup=[{"state": "FAILURE"}])
    before = _refs(remote), _refs(root)
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and out["state"] == "proposed" and out["refusals"] == [], out
    assert (out["pr"]["approvals"], out["pr"]["checks"], out["pr"]["auto_merge"]) == (
        1, "failing", True,
    )  # fmt: skip
    assert (_refs(remote), _refs(root)) == before
    assert _record(root)[branch]["seen"]["checks"] == "failing"


def test_auto_merge_left_off_is_tried_once_then_said(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R15: a refusal is GitHub's reason and the button to press, never a failed close; once GitHub
    allows it, the next run turns it on."""
    root = _repo(tmp_path)
    fake.set(auto_refused="Auto merge is not allowed")
    _proposed(root, capsys, monkeypatch)
    calls = len(fake.ran("api", "graphql"))
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and out["refusals"] == [] and out["state"] == "proposed", out
    assert "not allowed" in (out["pr"]["why"] or "") and "Rebase and merge" in out["next"]
    assert len(fake.ran("api", "graphql")) == calls + 1, "one try a run"
    fake.set(auto_refused=None)
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and out["pr"]["auto_merge"] is True and "Rebase and merge" not in out["next"]
    _never_merges(fake())


def test_an_unreadable_pull_request_stops_the_run(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R4, R15: never guessed merged or closed: exit 1 and nothing changed."""
    root = _repo(tmp_path)
    _proposed(root, capsys, monkeypatch)
    before = _record(root)
    monkeypatch.setenv("FAKE_GH_FAIL_PR", "view")
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 1 and "couldn't read pull request" in out["refusals"][0]
    assert _record(root) == before


def test_a_second_change_is_refreshed_after_the_first_merges(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R16: two PRs each filing an entry: the second, brought up to date, holds both, on the new
    base, one change commit and one `Close`, its trailers and its author date the first ones."""
    root = _repo(tmp_path)
    _, one = _proposed(root, capsys, monkeypatch, "one",
                       held=ENTRY.format(id="2026-12-01-1", title="One"))  # fmt: skip
    _, two = _proposed(root, capsys, monkeypatch, "two",
                       held=ENTRY.format(id="2026-12-01-2", title="Two"))  # fmt: skip
    old = _git(remote, "show", "-s", "--format=%aI%n%B", two)
    texts = [(p["title"], p["body"]) for p in fake()["prs"]]
    _merge(tmp_path, remote, fake, one)
    assert _close(root, "001", capsys, monkeypatch)[0] == 0
    code, out = _close(root, "002", capsys, monkeypatch)
    assert code == 0 and out["state"] == "proposed", out
    assert _line(remote, two) == [f"Close {two}", f"ship {two}", f"Close {one}", f"ship {one}",
                                  "init"]  # fmt: skip
    register = _git(remote, "show", f"{two}:.sdlc/work/inbox.md")
    assert "One" in register and "Two" in register
    new = _git(remote, "show", "-s", "--format=%aI%n%B", two)
    base = _git(remote, "rev-parse", "main")
    was = _git(remote, "rev-parse", "main~2")
    assert new == old.replace(f"Sdlc-Base: {was}", f"Sdlc-Base: {base}") != old
    assert [(p["title"], p["body"]) for p in fake()["prs"]] == texts
    assert len(fake()["prs"]) == 2


def test_only_another_ship_measures_the_change_again(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R16: a new `Close` for a moved base alone keeps the first one's measured trailers; one for a
    change shipped again carries its own."""
    root = _repo(tmp_path)
    now = ["first"]
    monkeypatch.setattr(
        sdlc.closing,
        "measure_change",
        lambda *a: ({"coverage": "full"}, [f"Sdlc-Totals: {now[0]}"]),
    )

    def totals() -> list[str]:
        said = _git(remote, "show", "-s", "--format=%B", branch).splitlines()
        return [line for line in said if line.startswith("Sdlc-Totals")]

    tree, branch = _proposed(root, capsys, monkeypatch)
    now[0] = "second"
    _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")
    assert _close(root, "001", capsys, monkeypatch)[0] == 0
    assert _line(remote, branch)[2] == "Theirs" and totals() == ["Sdlc-Totals: first"]
    _more(tree)
    assert _close(root, "001", capsys, monkeypatch)[0] == 0
    assert totals() == ["Sdlc-Totals: second"]


def test_a_refresh_keeps_the_author_date(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R16: the day it was proposed, not the day its base moved."""
    root = _repo(tmp_path)
    with monkeypatch.context() as m:
        m.setenv("GIT_AUTHOR_DATE", "2026-12-01T10:00:00+00:00")
        _, branch = _proposed(root, capsys, monkeypatch)
    _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")
    assert _close(root, "001", capsys, monkeypatch)[0] == 0
    assert _git(remote, "show", "-s", "--format=%aI", branch).startswith("2026-12-01T10:00:00")
    assert _line(remote, branch)[2] == "Theirs"


def test_a_change_shipped_again_is_measured_and_told_again(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R16: another ship of a proposed change pushes it with the lease, and the PR's text and the
    `Close` commit's date are the new one's."""
    root = _repo(tmp_path)
    with monkeypatch.context() as m:
        m.setenv("GIT_AUTHOR_DATE", "2026-12-01T10:00:00+00:00")
        tree, branch = _proposed(root, capsys, monkeypatch)
    intent = tree / ".sdlc" / "work" / branch / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8") + "\nA second thought.\n")
    (tree / "thing.txt").write_text("the change, better\n", encoding="utf-8")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "more of it")
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and out["state"] == "proposed", out
    (pr,) = fake()["prs"]
    assert "A second thought." in pr["body"]
    assert _line(remote, branch) == [f"Close {branch}", "more of it", f"ship {branch}", "init"]
    assert not _git(remote, "show", "-s", "--format=%aI", branch).startswith("2026-12-01")
    message = _git(remote, "show", "-s", "--format=%B", branch)
    assert "Sdlc-LandedVia: way=pr commits=2" in message


def test_a_refresh_that_stopped_before_its_push_is_finished(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R14, R16: killed once the new `Close` was recorded, the next run pushes it."""
    root = _repo(tmp_path)
    _, branch = _proposed(
        root, capsys, monkeypatch, held=ENTRY.format(id="2026-12-01-1", title="H")
    )
    _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")

    def killed(*args):
        raise Stopped

    with monkeypatch.context() as m:
        m.setattr(sdlc.closing, "_push_change", killed)
        with pytest.raises(Stopped):
            _close(root, "001", capsys, monkeypatch)
    assert _git(remote, "rev-parse", branch) != _record(root)[branch]["close"]
    # 588: `--check` tells this stale, close's own push left unfinished, from a base that moved.
    code, out = _close(root, "001", capsys, monkeypatch, check_only=True)
    assert (code, out["state"], out.get("unfinished")) == (0, "stale", True), out
    _once(root, remote, branch, fake, _close(root, "001", capsys, monkeypatch))
    assert "Theirs" in _line(remote, branch)


def test_a_rebase_that_conflicts_changes_nothing(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R17: aborted: the branch, the remote and the PR as they were, `/sdlc:ship` named; once it is
    shipped again on the new base, the same PR is updated."""
    root = _repo(tmp_path)
    tree, branch = _proposed(root, capsys, monkeypatch)
    _push_theirs(_teammate(tmp_path, remote), "main", {"thing.txt": "theirs\n"}, "Theirs")
    tip, before, prs = _git(root, "rev-parse", branch), _refs(remote), fake()["prs"]
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 1 and "/sdlc:ship 001" in out["refusals"][0], out
    assert (_git(root, "rev-parse", branch), _refs(remote), fake()["prs"]) == (tip, before, prs)
    assert _git(tree, "status", "--porcelain") == "" and not sdlc._rebasing(tree)
    assert _record(root)[branch]["seen"]["problem"] == "conflict"
    # What ship's `base` and `resolve` leave: the change on the new base, its conflict settled.
    subprocess.run(["git", "-C", str(tree), "rebase", "-q", "main"], capture_output=True)
    (tree / "thing.txt").write_text("theirs\nand the change\n", encoding="utf-8")
    _git(tree, "add", "-A")
    subprocess.run(["git", "-C", str(tree), "rebase", "--continue"], check=True,
                   env={**os.environ, "GIT_EDITOR": "true"}, capture_output=True)  # fmt: skip
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and out["state"] == "proposed", out
    assert len(fake()["prs"]) == 1 and "problem" not in _record(root)[branch]["seen"]
    assert _git(remote, "show", f"{branch}:thing.txt") == "theirs\nand the change"


@pytest.mark.parametrize("moved", [False, True])
def test_a_merged_change_is_finished(tmp_path, fake, remote, capsys, monkeypatch, moved) -> None:
    """R18, R19: merged onto the same base, or cleanly onto one that moved: the base branch here is
    the remote's, the change's commits then its `Close`, its worktree, branch, record and refs gone,
    its issue archived though GitHub closed it, and nothing committed or pushed."""
    root = _repo(tmp_path)
    tree, branch = _proposed(
        root, capsys, monkeypatch, held=ENTRY.format(id="2026-12-01-1", title="H")
    )
    if moved:
        _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")
    sha = _merge(tmp_path, remote, fake, branch)
    before = _refs(remote)
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and out["state"] == "merged", out
    assert out["done"] == ["merge", "verify", "archive", "record landing", "remove worktree",
                           "delete branch"]  # fmt: skip
    assert _git(root, "rev-parse", "main") == sha == _git(remote, "rev-parse", "main")
    assert _line(root, "main")[:2] == [f"Close {branch}", f"ship {branch}"]
    assert not tree.exists() and branch not in _git(root, "branch", "--list")
    assert _refs(remote) == before and _record(root) == {}
    assert "refs/sdlc/" not in _refs(root)
    (issue,) = fake()["issues"]
    assert issue["state"] == "CLOSED" and "| shipped |" in issue["body"]
    assert out["archive"]["location"] == issue["url"]
    changes = sdlc.closed_changes(root, None, "main")
    assert [c["name"] for c in changes] == [branch]


def test_a_merged_change_s_seeds_lose_their_filed_notes(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """545 R9: notes left for a bug the change fixes stay while its pull request waits, the
    register here still holding the bug, and go once a close finishes it."""
    root = _repo(tmp_path)
    bug = "## [2026-12-01-5] [bug] Drafts vanish\n\nThey do.\n\nSeverity: high\n"
    (root / ".sdlc" / "work" / "inbox.md").write_text(f"# Register\n\n{bug}", encoding="utf-8")
    _git(root, "commit", "-qam", "File 2026-12-01-5")
    _git(root, "push", "-q", "origin", "main")
    notes = sdlc._reports_dir(root) / "notes" / "2026-12-01-5.md"
    notes.parent.mkdir()
    notes.write_text("# Drafts vanish\n", encoding="utf-8")
    _, branch = _proposed(root, capsys, monkeypatch, fixes="[2026-12-01-5]")
    assert notes.is_file(), "proposed, and not landed"
    _merge(tmp_path, remote, fake, branch)
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and out["state"] == "merged", out
    assert out.get("notes_removed") == ["2026-12-01-5"] and not notes.exists(), out


def test_two_commits_and_a_moved_base(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R18: each of the change's commits is checked against its own."""
    root = _repo(tmp_path)
    tree, branch = _shipped(root)
    (tree / "more.txt").write_text("x\n", encoding="utf-8")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "more")
    assert _close(root, "001", capsys, monkeypatch)[0] == 0
    _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")
    _merge(tmp_path, remote, fake, branch)
    assert _close(root, "001", capsys, monkeypatch)[0] == 0
    assert _line(root, "main")[:4] == [f"Close {branch}", "more", f"ship {branch}", "Theirs"]


def test_a_merge_that_isn_t_what_was_proposed_is_refused(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R18: the head GitHub merged must be the one close pushed, and each tree the proposed one."""
    root = _repo(tmp_path)
    tree, branch = _proposed(root, capsys, monkeypatch)
    _merge(tmp_path, remote, fake, branch)
    n, good = fake()["prs"][0]["number"], fake()["prs"][0]["headRefOid"]
    fake.pr(n, headRefOid=_git(root, "rev-parse", "main"))
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 1 and "the commit close pushed" in " ".join(out["refusals"]), out
    fake.pr(n, headRefOid=good)
    # The right subjects and counts over another file: the trees alone tell.
    clone = _teammate(tmp_path, remote)
    _git(clone, "checkout", "-q", "-B", "work", "origin/main~2")
    for sha in (_git(clone, "rev-parse", "origin/main~1"), _git(clone, "rev-parse", "origin/main")):
        _git(clone, "cherry-pick", "-n", sha)
        (clone / "extra.txt").write_text(sha, encoding="utf-8")
        _git(clone, "add", "-A")
        _git(clone, "commit", "-q", "-C", sha)
    _git(clone, "push", "-q", "--force", "origin", "work:main")
    fake.pr(n, mergeCommit={"oid": _git(clone, "rev-parse", "work")})
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 1 and "doesn't hold the files" in " ".join(out["refusals"]), out
    assert tree.exists() and branch in _git(root, "branch", "--list")


DEPLOY = PR + '[commands]\nland_deploy = "echo {id} >> deployed"\n'
CLEAN = 'close_cleanup = "echo {id} >> cleaned"\nclose_cleanup_runs = true\n'


def test_the_deploy_and_the_cleanup_run_once_after_the_merge(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R19: neither runs at the proposal; both run as a local close runs them once it merged."""
    root = _repo(tmp_path, DEPLOY + CLEAN)
    _, branch = _proposed(root, capsys, monkeypatch)
    assert not (root / "deployed").exists() and not (root / "cleaned").exists()
    _merge(tmp_path, remote, fake, branch)
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and out["done"][-2:] == ["deploy", "cleanup"], out
    assert (root / "deployed").read_text() == (root / "cleaned").read_text() == "001\n"
    assert sdlc.deploy_record(root) == {}


# Left out, each the same stop as the one it equals, since nothing is written between the two:
# before `_step_shape`, after `_step_take_base`; before `_step_archive`, after `_step_shape`;
# before `_step_record_landing`, after `_step_archive`; before `_note_deploying`, before
# `_step_record_landing`. After `_step_remove_worktree` there is no change left to find, as a
# local close.
@pytest.mark.parametrize(
    "stop, before",
    [
        ("_step_take_base", True),
        ("_step_take_base", False),
        ("_step_shape", False),
        ("_step_archive", False),
        ("_step_record_landing", False),
        ("_step_remove_worktree", True),
        ("_note_deploying", False),
    ],
)
def test_a_finish_stopped_at_any_step_runs_the_deploy_once(
    tmp_path, fake, remote, capsys, monkeypatch, stop, before
) -> None:
    """R19: killed before or after each step, the rerun finishes and the deploy ran once."""
    root = _repo(tmp_path, DEPLOY)
    _, branch = _proposed(root, capsys, monkeypatch)
    _merge(tmp_path, remote, fake, branch)
    whole = getattr(_owner(stop), stop)

    def killed(*args):
        if not before:
            whole(*args)
        raise Stopped

    with monkeypatch.context() as m:
        m.setattr(_owner(stop), stop, killed)
        with pytest.raises(Stopped):
            _close(root, "001", capsys, monkeypatch)
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and out["done"][-1] == "deploy", out
    assert (root / "deployed").read_text() == "001\n"
    assert _record(root) == {} and sdlc.deploy_record(root) == {}


def test_a_deploy_the_person_ended_is_never_opened_again(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R19: a finish stopped once it had opened the deploy, whose entry the person then took out
    with their word that it is done: the rerun tidies up and runs no deploy."""
    root = _repo(tmp_path, DEPLOY)
    _, branch = _proposed(root, capsys, monkeypatch)
    _merge(tmp_path, remote, fake, branch)

    def killed(c):
        raise Stopped

    with monkeypatch.context() as m:
        m.setattr(sdlc.closing, "_step_remove_worktree", killed)
        with pytest.raises(Stopped):
            _close(root, "001", capsys, monkeypatch)
    assert sdlc.cmd_deployed(root, "001") == 0
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and "delete branch" in out["done"], out
    assert not (root / "deployed").exists() and out["deploy"]["ran"] is False


def test_nothing_that_finishes_is_forced(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R19: no git command of the finishing run forces, resets hard, pushes or commits."""
    root = _repo(tmp_path)
    _, branch = _proposed(root, capsys, monkeypatch)
    _merge(tmp_path, remote, fake, branch)
    ran = _spied(monkeypatch)
    assert _close(root, "001", capsys, monkeypatch)[0] == 0
    bad = [a for a in ran if a[0] in ("push", "commit", "commit-tree", "stash", "rebase")
           or {"--force", "-f", "-D", "--hard"} & set(a)]  # fmt: skip
    assert not bad and ["branch", "-d", branch] in ran, bad


def _more(tree: Path) -> str:
    """Another ship of a proposed change: a commit its pull request doesn't hold."""
    (tree / "thing.txt").write_text("the change, fixed\n", encoding="utf-8")
    _git(tree, "commit", "-q", "-am", "the fix")
    return _git(tree, "rev-parse", "HEAD")


@pytest.mark.parametrize("how", ["rebase", "squash"])
def test_a_commit_that_never_merged_is_never_lost(
    tmp_path, fake, remote, capsys, monkeypatch, how
) -> None:
    """R19, R20: shipped again, then the earlier head merged before close pushed the rest: `--check`
    and the run refuse before they write anything, `--unrecorded` too, and name the commit and the
    way on, which finishes the change and keeps the commit."""
    root = _repo(tmp_path)
    tree, branch = _proposed(root, capsys, monkeypatch)
    fix = _more(tree)
    _merge(tmp_path, remote, fake, branch, how)
    flags = {"unrecorded": True} if how == "squash" else {}
    before = _git(root, "rev-parse", "main"), _refs(remote)
    for more in ({"check_only": True}, {}):
        code, out = _close(root, "001", capsys, monkeypatch, **more, **flags)
        why = " ".join(out["refusals"])
        assert code == 1 and "the fix" in why and "merged without" in why and not out["done"], out
        assert _git(root, "branch", "--contains", fix, "--format=%(refname:short)") == branch
        assert tree.exists() and (_git(root, "rev-parse", "main"), _refs(remote)) == before
    (back,) = [part for part in why.split("`") if "reset --keep" in part]
    _git(root, "branch", "kept", branch)
    subprocess.run(["sh", "-c", back], check=True, capture_output=True)
    assert _yes(root, "001", capsys, monkeypatch, **flags)[0] == 0 and not tree.exists()
    assert _git(root, "rev-parse", "kept") == fix


def test_a_commit_made_while_it_finishes_is_never_lost(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R19: the branch is read again right before it is moved."""
    root = _repo(tmp_path)
    tree, branch = _proposed(root, capsys, monkeypatch)
    _merge(tmp_path, remote, fake, branch)
    whole, made = sdlc.land_change._step_take_base, []

    def late(c):
        made.append(_more(tree))
        return whole(c)

    with monkeypatch.context() as m:
        m.setattr(sdlc.land_change, "_step_take_base", late)
        code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 1 and "the fix" in " ".join(out["refusals"]) and out["done"] == ["merge"], out
    assert _git(root, "rev-parse", branch) == made[0] and tree.exists()


@pytest.mark.parametrize("stop", ["_pr_commit", "_push_change"])
def test_a_refresh_stopped_before_its_push_still_finishes_what_merged(
    tmp_path, fake, remote, capsys, monkeypatch, stop
) -> None:
    """R19: the branch rebased and its new commit never pushed, then the earlier head merged: the
    same change on another base, so nothing would be lost and it finishes."""
    root = _repo(tmp_path)
    tree, branch = _proposed(root, capsys, monkeypatch)
    _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")

    def killed(*args):
        raise Stopped

    with monkeypatch.context() as m:
        m.setattr(_owner(stop), stop, killed)
        with pytest.raises(Stopped):
            _close(root, "001", capsys, monkeypatch)
    _merge(tmp_path, remote, fake, branch)
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and not tree.exists(), out


@pytest.mark.parametrize("how, said", [("squash", "squashed"), ("merge", "merge commit")])
def test_a_wrong_merge_is_refused_then_finished_unrecorded(
    tmp_path, fake, remote, capsys, monkeypatch, how, said
) -> None:
    """R20: named, with what won't count it, and nothing local gone; `--unrecorded` then tidies up
    with no commit on the base branch, keeping the change's artifacts at its ref."""
    root = _repo(tmp_path, DEPLOY)
    tree, branch = _proposed(root, capsys, monkeypatch)
    sha = _merge(tmp_path, remote, fake, branch, how)
    code, out = _close(root, "001", capsys, monkeypatch)
    why = " ".join(out["refusals"])
    assert code == 1 and said in why and "won't count" in why and "--unrecorded" in why, out
    assert tree.exists() and branch in _git(root, "branch", "--list")
    assert _record(root)[branch]["seen"].get("problem") == "shape" and out["done"] == []
    assert "won't count it" in _said(root, capsys, monkeypatch)[0]
    code, out = _close(root, "001", capsys, monkeypatch, unrecorded=True)
    assert code == 0 and "won't count" in out["unrecorded"], out
    assert _git(root, "rev-parse", "main") == sha == _git(remote, "rev-parse", "main")
    assert not tree.exists() and branch not in _git(root, "branch", "--list")
    assert _record(root) == {} and (root / "deployed").read_text() == "001\n"
    kept = _git(root, "show", f"{out['artifacts_kept']}^:.sdlc/work/{branch}/intent.md")
    assert "stage: shipped" in kept


@pytest.mark.parametrize("stop", ["_pr_commit", "_save"])
def test_unrecorded_finishes_after_a_refresh_that_stopped(
    tmp_path, fake, remote, capsys, monkeypatch, stop
) -> None:
    """532 R8: the branch rebased and the record still naming the commit before it, then the pushed
    head squashed: `--unrecorded` finishes on its first run, leaving no worktree, branch or
    record."""
    root = _repo(tmp_path)
    tree, branch = _proposed(root, capsys, monkeypatch)
    _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")

    def killed(*args, **more):
        raise Stopped

    with monkeypatch.context() as m:
        m.setattr(_owner(stop), stop, killed)
        with pytest.raises(Stopped):
            _close(root, "001", capsys, monkeypatch)
    assert _git(root, "rev-parse", branch) != _record(root)[branch]["commit"]
    _merge(tmp_path, remote, fake, branch, "squash")
    code, out = _yes(root, "001", capsys, monkeypatch, unrecorded=True)
    assert code == 0 and "delete branch" in out["done"], out
    assert not tree.exists() and branch not in _git(root, "branch", "--list")
    assert _record(root) == {}


@pytest.mark.parametrize("after", ["_unmerged", "_step_unrecorded", "_step_record_landing"])
def test_a_commit_after_unrecorded_verified_is_never_lost(
    tmp_path, fake, remote, capsys, monkeypatch, after
) -> None:
    """532 R9: a commit that reaches the branch once it was checked, or while the rest of the checks
    run: the branch isn't moved off it or deleted, and close says it stopped there."""
    root = _repo(tmp_path)
    tree, branch = _proposed(root, capsys, monkeypatch)
    _merge(tmp_path, remote, fake, branch, "squash")
    whole, made = getattr(_owner(after), after), []
    verify = sdlc.land_change._step_unrecorded

    def late(c):
        err = whole(c)
        made.append(_more(tree))
        return err

    def during(c):
        # Only this step's `_unmerged()`: the ones before it run before `verify` reads the branch.
        with monkeypatch.context() as inner:
            inner.setattr(_owner(after), after, late)
            return verify(c)

    with monkeypatch.context() as m:
        if after == "_unmerged":
            m.setattr(sdlc.land_change, "_step_unrecorded", during)
        else:
            m.setattr(_owner(after), after, late)
        code, out = _yes(root, "001", capsys, monkeypatch, unrecorded=True)
    assert code == 1 and "delete branch failed" in " ".join(out["refusals"]), out
    assert _git(root, "rev-parse", branch) == made[0]


def test_unrecorded_is_refused_when_it_would_lose_something(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R20: with nothing proposed, while it waits, on the right shape, and on a merged tree that
    isn't what was proposed."""
    root = _repo(tmp_path)
    tree, branch = _shipped(root)

    def refused(said: str) -> None:
        code, out = _close(root, "001", capsys, monkeypatch, unrecorded=True)
        assert code == 1 and said in " ".join(out["refusals"]), out
        assert tree.exists() and branch in _git(root, "branch", "--list")

    refused("no pull request recorded")
    assert _close(root, "001", capsys, monkeypatch)[0] == 0
    refused("not merged")
    main = _git(remote, "rev-parse", "main")
    _merge(tmp_path, remote, fake, branch)
    refused("merged as it was proposed")
    _git(root, "reset", "-q", "--keep", main)
    _git(remote, "update-ref", "refs/heads/main", main)
    n = fake()["prs"][0]["number"]
    fake.pr(n, state="OPEN")
    _merge(tmp_path, remote, fake, branch, "squash")
    clone = _teammate(tmp_path, remote)
    (clone / "extra.txt").write_text("x\n", encoding="utf-8")
    _git(clone, "add", "-A")
    _git(clone, "commit", "-q", "--amend", "--no-edit")
    _git(clone, "push", "-q", "--force", "origin", "main")
    fake.pr(n, mergeCommit={"oid": _git(clone, "rev-parse", "main")})
    refused("isn't what close proposed")


def test_a_closed_pull_request_names_both_ways_on(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R21: exit 0, `closed`, nothing done; reopened, it waits again."""
    root = _repo(tmp_path)
    tree, _ = _proposed(root, capsys, monkeypatch)
    n = fake()["prs"][0]["number"]
    fake.pr(n, state="CLOSED")
    for flags in ({"check_only": True}, {}):
        code, out = _close(root, "001", capsys, monkeypatch, **flags)
        assert code == 0 and out["state"] == "closed" and out["refusals"] == [], out
        assert "/sdlc:drop 001" in out["next"] and "reopen" in out["next"]
    assert tree.exists()
    fake.pr(n, state="OPEN")
    assert _close(root, "001", capsys, monkeypatch)[1]["state"] == "proposed"


def _dropped(root: Path, tree: Path, branch: str, capsys) -> tuple[int, dict]:
    intent = tree / ".sdlc" / "work" / branch / "intent.md"
    if "## Dropped" not in intent.read_text(encoding="utf-8"):
        with intent.open("a", encoding="utf-8") as f:
            f.write("\n## Dropped\n\nThe problem went away.\n")
    capsys.readouterr()
    code = sdlc.cmd_drop(root, branch[:3])
    return code, json.loads(capsys.readouterr().out)


@pytest.mark.parametrize("state", ["OPEN", "CLOSED"])
def test_a_proposed_change_can_be_dropped(
    tmp_path, fake, remote, capsys, monkeypatch, state
) -> None:
    """R21: shipped and never merged: closing the drop withdraws an open PR with the reason, then
    records it on its issue with no commit (554), leaving the remote's branch."""
    root = _repo(tmp_path)
    tree, branch = _proposed(root, capsys, monkeypatch)
    n = fake()["prs"][0]["number"]
    fake.pr(n, state=state)
    code, out = _dropped(root, tree, branch, capsys)
    assert code == 0 and out["reached"] == "shipped", out
    assert out["pull_request"] == fake()["prs"][0]["url"]
    _, shown = _close(root, "001", capsys, monkeypatch, check_only=True)
    assert shown["asks"] is True and f"withdraw #{n}" in shown["question"], shown
    assert fake()["prs"][0]["state"] == state
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0, out
    assert fake()["prs"][0]["state"] == "CLOSED"
    said = fake()["prs"][0]["comments"]
    assert ["The problem went away." in c for c in said] == ([True] if state == "OPEN" else [])
    assert _line(root, "main") == ["init"] and sdlc.kept_drops(root) == [branch]
    assert not tree.exists() and _record(root) == {}
    assert "refs/sdlc/" not in _refs(root).replace("refs/sdlc/dropped/", "")
    assert branch in _refs(remote) and f"--delete {branch}" in out["branch_left"]


def test_a_merged_or_unproposed_change_is_never_dropped(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R21: `drop` refuses a shipped change with no PR, one whose PR merged, and one it can't
    read; and a drop whose PR merged since is refused at its close."""
    root = _repo(tmp_path)
    tree, branch = _shipped(root)
    code, out = _dropped(root, tree, branch, capsys)
    assert code == 1 and "is shipped" in " ".join(out["refusals"])
    _git(tree, "checkout", "-q", "--", ".")
    assert _close(root, "001", capsys, monkeypatch)[0] == 0
    with monkeypatch.context() as m:
        m.setenv("FAKE_GH_FAIL_PR", "view")
        code, out = _dropped(root, tree, branch, capsys)
        assert code == 1 and "couldn't be read" in " ".join(out["refusals"])
    n = fake()["prs"][0]["number"]
    fake.pr(n, state="MERGED")
    code, out = _dropped(root, tree, branch, capsys)
    assert code == 1 and "merged" in " ".join(out["refusals"])
    fake.pr(n, state="OPEN")
    assert _dropped(root, tree, branch, capsys)[0] == 0
    fake.pr(n, state="MERGED")
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 1 and "isn't a drop" in " ".join(out["refusals"])
    assert tree.exists()


def test_a_pull_request_that_merges_as_it_is_withdrawn_is_no_drop(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R21: merged between close's reading and its withdrawal, which then finds none open: the
    change landed, so no drop is recorded."""
    root = _repo(tmp_path)
    tree, branch = _proposed(root, capsys, monkeypatch)
    assert _dropped(root, tree, branch, capsys)[0] == 0
    whole = sdlc.closing._checkout_refusals

    def merging(c):
        _merge(tmp_path, remote, fake, branch)
        return whole(c)

    with monkeypatch.context() as m:
        m.setattr(sdlc.closing, "_checkout_refusals", merging)
        code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 1 and "isn't a drop" in " ".join(out["refusals"]), out
    assert _line(root, "main") == ["init"] and tree.exists()


def _run_printed(out: dict) -> None:
    """Run the one `git reset --keep` a refusal prints, as the person would."""
    (back,) = [part for part in " ".join(out["refusals"]).split("`") if "reset --keep" in part]
    subprocess.run(["sh", "-c", back], check=True, capture_output=True)


@pytest.mark.parametrize("reworded", [False, True])
def test_a_dropped_change_that_merged_keeps_what_was_shipped_since(
    tmp_path, fake, remote, capsys, monkeypatch, reworded
) -> None:
    """532 R5: proposed, shipped again, dropped, then the earlier head merged: the command goes back
    to before the drop, also one a second /sdlc:drop reworded, so the later commit is still the
    branch's; the next close lists it, and its own way on finishes the change and keeps it."""
    root = _repo(tmp_path)
    tree, branch = _proposed(root, capsys, monkeypatch)
    fix = _more(tree)
    assert _dropped(root, tree, branch, capsys)[0] == 0
    if reworded:
        intent = tree / ".sdlc" / "work" / branch / "intent.md"
        text = intent.read_text(encoding="utf-8")
        intent.write_text(text.replace("went away", "moved"), encoding="utf-8")
        _git(tree, "commit", "-q", "-am", "Say why better")
    _merge(tmp_path, remote, fake, branch)
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 1 and "isn't a drop" in " ".join(out["refusals"]), out
    _run_printed(out)
    assert _git(root, "rev-parse", branch) == fix
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 1 and "the fix" in " ".join(out["refusals"]) and tree.exists(), out
    _git(root, "branch", "kept", branch)
    _run_printed(out)
    assert _yes(root, "001", capsys, monkeypatch)[0] == 0 and not tree.exists()
    assert _git(root, "rev-parse", "kept") == fix


def test_a_dropped_change_that_merged_is_put_back_and_finished(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """532 R6: not shipped again, the command leaves the branch at the commit that was proposed, and
    the next close finishes the change."""
    root = _repo(tmp_path)
    tree, branch = _proposed(root, capsys, monkeypatch)
    proposed = _record(root)[branch]["commit"]
    assert _dropped(root, tree, branch, capsys)[0] == 0
    _merge(tmp_path, remote, fake, branch)
    _run_printed(_close(root, "001", capsys, monkeypatch)[1])
    assert _git(root, "rev-parse", branch) == proposed
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and not tree.exists() and _record(root) == {}, out


def test_commits_after_the_drop_are_named_before_the_reset(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """532 R7: the reset would take them, so they are listed with the branch to keep them on, said
    before it; one in the change's own folder alone isn't work to keep."""
    root = _repo(tmp_path)
    tree, branch = _proposed(root, capsys, monkeypatch)
    assert _dropped(root, tree, branch, capsys)[0] == 0
    (tree / ".sdlc" / "work" / branch / "notes.md").write_text("x\n", encoding="utf-8")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "a note of its own")
    (tree / "late.txt").write_text("x\n", encoding="utf-8")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "a late thought")
    late = _git(tree, "rev-parse", "HEAD")
    _merge(tmp_path, remote, fake, branch)
    _, out = _close(root, "001", capsys, monkeypatch)
    why = " ".join(out["refusals"])
    assert "a late thought" in why and "a note of its own" not in why, out
    assert why.index("a late thought") < why.index(f"git -C {tree} branch <name>")
    assert why.index("branch <name>") < why.index("reset --keep")
    _git(tree, "branch", "kept")
    _run_printed(out)
    assert _close(root, "001", capsys, monkeypatch)[0] == 0 and not tree.exists()
    assert _git(root, "rev-parse", "kept") == late


def test_a_drop_never_committed_is_undone_in_the_file(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """532: with no commit to undo, no reset is printed: the edit to the intent is what to undo."""
    root = _repo(tmp_path)
    tree, branch = _proposed(root, capsys, monkeypatch)
    _merge(tmp_path, remote, fake, branch)
    intent = tree / ".sdlc" / "work" / branch / "intent.md"
    text = intent.read_text(encoding="utf-8").replace("stage: shipped", "stage: dropped", 1)
    intent.write_text(text, encoding="utf-8")
    code, out = _close(root, "001", capsys, monkeypatch)
    why = " ".join(out["refusals"])
    assert code == 1 and "never committed" in why and "intent.md" in why, out
    assert "reset --keep" not in why


@pytest.mark.parametrize("opened", [False, True])
def test_a_change_pushed_and_never_recorded_as_proposed_can_be_dropped(
    tmp_path, fake, remote, capsys, monkeypatch, opened
) -> None:
    """R21: a first run stopped past its push, before its pull request or before recording it: the
    drop goes through, and closing it withdraws the one it finds."""
    root = _repo(tmp_path)
    tree, branch = _shipped(root)

    def killed(c):
        raise Stopped

    with monkeypatch.context() as m:
        m.setattr(sdlc.land_change, "_tell_github", killed)
        with pytest.raises(Stopped):
            _close(root, "001", capsys, monkeypatch)
    entry = _record(root)[branch]
    assert entry["pushed"] and "number" not in entry
    if opened:
        _tracker(root).propose({**CHANGE, "branch": branch, "sha": entry["close"]})
    code, out = _dropped(root, tree, branch, capsys)
    assert code == 0 and out["reached"] == "shipped", out
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and sdlc.kept_drops(root) == [branch], out
    assert [p["state"] for p in fake()["prs"]] == (["CLOSED"] if opened else [])
    assert not tree.exists() and _record(root) == {}


def _state(root: Path) -> tuple:
    """Everything a close could write here: refs, objects, the record, a fetch, the trees."""
    fetched = root / ".git" / "FETCH_HEAD"
    return (_refs(root), _git(root, "count-objects", "-v"), _record(root),
            fetched.exists() and fetched.stat().st_mtime_ns, _git(root, "worktree", "list"),
            _git(root, "status", "--porcelain"), sdlc.deploy_record(root))  # fmt: skip


def test_check_writes_nothing_and_asks_only_what_no_yes_covers(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R22: through each state, `--check` leaves the repo, the remote and GitHub as they were, and
    `asks` is false only for the runs the first yes named."""
    root = _repo(tmp_path, DEPLOY + CLEAN)

    def check(**flags) -> dict:
        before = _state(root), _refs(remote), fake()["prs"], fake()["issues"]
        code, out = _close(root, "001", capsys, monkeypatch, check_only=True, **flags)
        assert code == 0, out
        assert (_state(root), _refs(remote), fake()["prs"], fake()["issues"]) == before
        return out

    tree, branch = _shipped(root)
    first = check()
    assert first["state"] is None and first["asks"] is True
    ran = ("then run its deploy echo 001 >> deployed from the main checkout, "
           "then run echo 001 >> cleaned? (yes / no)")  # fmt: skip
    assert first["question"].startswith(
        f'Propose {branch}: push its branch with its "Close {branch}" commit to origin and open a '
        "pull request into main, which GitHub merges by rebase once its rules pass; then, on a "
        "later /sdlc:close 001, bring that branch up to date with a leased push if main has "
        "moved, or, once merged, fast-forward main, archive it to its GitHub issue, remove its "
        "worktree and delete its branch, "
    )
    assert first["question"].endswith(ran)
    assert first["preview"].startswith(first["pr"]["title"] + "\n\nCloses #1")
    assert len(first["preview"].splitlines()) <= sdlc.PREVIEW_LINES + 1
    assert _yes(root, "001", capsys, monkeypatch)[0] == 0
    waiting = check()
    assert (waiting["state"], waiting["asks"]) == ("proposed", False) and "question" not in waiting
    _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")
    stale = check()
    assert (stale["state"], stale["asks"]) == ("stale", False)
    assert "unfinished" not in stale, "588: the base moved, which no push of close's left"
    assert _yes(root, "001", capsys, monkeypatch)[0] == 0
    (tree / "thing.txt").write_text("better\n", encoding="utf-8")
    _git(tree, "commit", "-q", "-am", "better")
    again = check()
    assert again["asks"] is True and again["question"].startswith(f"Propose {branch} again: ")
    assert _yes(root, "001", capsys, monkeypatch)[0] == 0
    assert check()["asks"] is False
    _merge(tmp_path, remote, fake, branch)
    merged = check()
    assert (merged["state"], merged["asks"]) == ("merged", False)
    assert "deploy (--check)" in merged["skipped"] and "cleanup (--check)" in merged["skipped"]
    asked = check(unrecorded=True)
    assert asked["asks"] is True and "without its record" in asked["question"]


CHANGED = [
    (DEPLOY, DEPLOY.replace(">> deployed", ">> elsewhere")),
    (DEPLOY + CLEAN, DEPLOY + CLEAN.replace(">> cleaned", ">> elsewhere")),
]


@pytest.mark.parametrize(
    "old, new, fetched",
    [(*CHANGED[0], False), (*CHANGED[1], True)],
    ids=["deploy", "cleanup-fetched"],
)
def test_a_changed_command_is_asked_again(
    tmp_path, fake, remote, capsys, monkeypatch, old, new, fetched
) -> None:
    """R22: a deploy or cleanup the first yes didn't name is a new question, even one that came
    with the base branch under the merged change, and even when something else fetched it between
    `--check` and the run: the run that finds it runs nothing."""
    root = _repo(tmp_path, old)
    _, branch = _proposed(root, capsys, monkeypatch)
    clone = _teammate(tmp_path, remote)
    _push_theirs(clone, "main", {".sdlc/config.toml": new}, "Move it")
    _merge(tmp_path, remote, fake, branch)
    _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
    assert out["asks"] is False and "approves" not in out, "nothing fetched says otherwise yet"
    if fetched:
        _git(root, "fetch", "-q", "origin")
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 1 and "another deploy or cleanup" in out["refusals"][0] and out["done"] == []
    assert not (root / "deployed").exists() and not (root / "elsewhere").exists()
    _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
    assert out["asks"] is True and "echo 001 >> elsewhere" in out["question"], out
    code, _ = _close(root, "001", capsys, monkeypatch, approved="another")
    assert code == 1 and not (root / "elsewhere").exists()
    assert _close(root, "001", capsys, monkeypatch, approved=out["approves"])[0] == 0
    assert (root / "elsewhere").exists()


def test_a_run_that_waits_approves_nothing_new(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R22: a command fetched between `--check` and a run that only brings the change up to date,
    or only waits, is never written down as one a yes covered: the next question names it."""
    root = _repo(tmp_path, DEPLOY)
    _, branch = _proposed(root, capsys, monkeypatch)
    first = _record(root)[branch]["approved"]
    assert first == {"deploy": "echo 001 >> deployed", "cleanup": None}
    _push_theirs(_teammate(tmp_path, remote), "main", {".sdlc/config.toml": CHANGED[0][1]}, "Move")
    assert _close(root, "001", capsys, monkeypatch, check_only=True)[1]["asks"] is False
    _git(root, "fetch", "-q", "origin")
    for _ in ("refreshed", "waits"):
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        assert _record(root)[branch]["approved"] == first
        _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
        assert out["asks"] is True and "elsewhere" in out["question"], out
    assert _yes(root, "001", capsys, monkeypatch)[0] == 0
    assert "elsewhere" in _record(root)[branch]["approved"]["deploy"]
    assert _close(root, "001", capsys, monkeypatch, check_only=True)[1]["asks"] is False


def test_a_proposal_nobody_was_asked_about_covers_no_command(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R22: a first run given no answer to its question proposes the change, which runs nothing,
    and leaves the deploy to be asked about before the run that would start it."""
    root = _repo(tmp_path, DEPLOY)
    _, branch = _shipped(root)
    assert _close(root, "001", capsys, monkeypatch)[0] == 0
    _merge(tmp_path, remote, fake, branch)
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 1 and "echo 001 >> deployed" in out["refusals"][0] and out["done"] == []
    assert _yes(root, "001", capsys, monkeypatch)[0] == 0 and (root / "deployed").exists()


def test_the_question_names_what_leaves_the_disk(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R22: what the change itself stops tracking is in the first question's preview, since the run
    that deletes it asks nothing, and in any later one; a base branch not fetched yet is said."""
    root = _repo(tmp_path)
    for name in (".env", "old.txt"):
        (root / name).write_text("kept here\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "two files")
    _git(root, "push", "-q", "origin", "main")
    tree, branch = _shipped(root)
    _git(tree, "rm", "-q", "--cached", ".env")
    _git(tree, "rm", "-q", "old.txt")
    (tree / ".env").unlink()
    with (tree / ".gitignore").open("a", encoding="utf-8") as f:
        f.write(".env\n")
    _git(tree, "commit", "-q", "-am", "stop tracking them")
    gone = {"ignored": [".env"], "other": ["old.txt"]}
    named = ["Deleted from the main checkout (now ignored): .env",
             "Deleted from the main checkout (removed): old.txt"]  # fmt: skip

    def check() -> dict:
        return _close(root, "001", capsys, monkeypatch, check_only=True)[1]

    out = check()
    assert out.get("deletes") == gone and set(named) <= set(out["preview"].splitlines()), out
    assert _yes(root, "001", capsys, monkeypatch)[0] == 0
    # Asked again while it waits, the question still names them.
    record = root / ".git" / "sdlc-proposals.json"
    entry = _record(root)[branch]
    record.write_text(json.dumps({branch: {**entry, "approved": {"deploy": "x"}}}))
    out = check()
    assert out["asks"] is True and set(named) <= set(out["preview"].splitlines()), out
    record.write_text(json.dumps({branch: entry}))
    _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")
    out = check()
    assert "isn't fetched" in out["deletes"].get("unknown", ""), out
    assert {k: out["deletes"][k] for k in gone} == gone
    _merge(tmp_path, remote, fake, branch)
    out = check()
    assert out["state"] == "merged" and "isn't fetched" in out["deletes"].get("unknown", ""), out
    assert {k: out["deletes"][k] for k in gone} == gone
    _git(root, "fetch", "-q", "origin")
    assert check()["deletes"] == gone
    assert (root / ".env").exists() and _close(root, "001", capsys, monkeypatch)[0] == 0
    assert not (root / ".env").exists() and not (root / "old.txt").exists()


# ---------------------------------------------------------------- 533: a teammate's fixups


ANA, BO = "Ana <ana@x.org>", "Bo <bo@x.org>"


def _fixup(
    clone: Path, branch: str, files: dict[str, str | Path | None], subject: str, author: str = ANA
) -> str:
    """A commit of `author`'s on top of `branch` on the remote, pushed; its sha. A file whose text
    is None is deleted, and one whose text is a `Path` is a symlink to it. Each goes into
    the index alone, so a path the filesystem would take for another, or refuse, is still the one
    committed."""
    _git(clone, "fetch", "-q", "origin")
    _git(clone, "checkout", "-q", "-f", "-B", "work", f"origin/{branch}")
    for name, text in files.items():
        if text is None:
            _git(clone, "update-index", "--force-remove", "--", name)
            continue
        blob = clone / ".git" / "fixup"
        blob.write_text(str(text), encoding="utf-8", newline="\n")
        sha = _git(clone, "hash-object", "-w", "--no-filters", str(blob))
        mode = "120000" if isinstance(text, Path) else "100644"
        _git(clone, "update-index", "--add", "--cacheinfo", f"{mode},{sha},{name}")
    _git(clone, "commit", "-q", "-m", subject, "--author", author)
    _git(clone, "push", "-q", "origin", f"work:{branch}")
    return _git(clone, "rev-parse", "work")


def _asked(root: Path, capsys, monkeypatch) -> dict:
    code, out = _close(root, "001", capsys, monkeypatch, check_only=True)
    assert code == 0, out
    return out


def _held(root: Path, remote: Path, branch: str) -> tuple:
    """What a refused fold leaves as it was: the remote, the branch here with its files, and the
    record."""
    tree = root / ".claude" / "worktrees" / branch
    return (_refs(remote), _git(root, "rev-parse", branch), _git(tree, "status", "--porcelain"),
            _record(root))  # fmt: skip


def test_check_names_every_fixup_and_writes_nothing(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """533 R2: whatever the proposal's yes covers, `--check` asks, naming each fixup by author and
    subject, oldest first, as commits nobody gated or reviewed here, with nothing fetched."""
    root = _repo(tmp_path)
    _, branch = _proposed(root, capsys, monkeypatch)
    clone = _teammate(tmp_path, remote)
    one = _fixup(clone, branch, {"thing.txt": "the change, fixed\n"}, "Fix a typo")
    two = _fixup(clone, branch, {"a b.txt": "x\n", "é.txt": "y\n"}, "Add two files", BO)

    def now() -> tuple:  # but the head the fake reads from the remote each time it is asked
        prs = [{k: v for k, v in p.items() if k != "headRefOid"} for p in fake()["prs"]]
        return _state(root), _refs(remote), prs, fake()["issues"]

    before = now()
    out = _asked(root, capsys, monkeypatch)
    assert now() == before
    assert not sdlc.closing._held_here(root, one), "nothing was fetched"
    assert (out["state"], out["asks"]) == ("stale", True), out
    assert "unfinished" not in out, "588: a teammate's commits, not close's own push"
    assert "Ana: Fix a typo; Bo: Add two files" in out["question"]
    assert "none of them gated or reviewed here" in out["question"]
    assert out["fold"] == {"tip": two, "commits": [
        {"sha": one, "author": "Ana", "subject": "Fix a typo", "paths": ["thing.txt"]},
        {"sha": two, "author": "Bo", "subject": "Add two files", "paths": ["a b.txt", "é.txt"]},
    ]}  # fmt: skip
    assert out["skipped"][0] == "fold (--check)"


def test_nothing_is_folded_without_its_own_yes(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """533 R3: with no key, the key of the question before the fixups, or one given before another
    arrived, the run lists them and changes nothing; the next question names every one."""
    root = _repo(tmp_path, DEPLOY)
    tree, branch = _shipped(root)
    first = _asked(root, capsys, monkeypatch)["approves"]
    assert _close(root, "001", capsys, monkeypatch, approved=first)[0] == 0
    clone = _teammate(tmp_path, remote)
    _fixup(clone, branch, {"one.txt": "x\n"}, "The first")
    early = _asked(root, capsys, monkeypatch)["approves"]
    _fixup(clone, branch, {"two.txt": "x\n"}, "The second", BO)
    before = _held(root, remote, branch)
    for flags in ({}, {"approved": first}, {"approved": early}):
        code, out = _close(root, "001", capsys, monkeypatch, **flags)
        said = " ".join(out["refusals"])
        assert code == 1 and "Ana: The first" in said and "Bo: The second" in said, out
        assert "close again" in said and "force" not in said and out["done"] == []
        assert _held(root, remote, branch) == before, flags
    out = _asked(root, capsys, monkeypatch)
    assert "Ana: The first; Bo: The second" in out["question"] and out["approves"] != early


def _fold(root: Path, remote: Path, branch: str, capsys, monkeypatch) -> dict:
    """A close whose question named the fixups there, answered yes: its report, once the remote,
    the branch here and the record are at the same two commits."""
    code, out = _yes(root, "001", capsys, monkeypatch)
    assert code == 0 and out["state"] == "proposed", out
    entry, tip = _record(root)[branch], _git(remote, "rev-parse", branch)
    assert entry["pushed"] == entry["close"] == tip and "folded" not in entry
    assert (
        _git(root, "rev-parse", branch) == entry["commit"] == _git(remote, "rev-parse", f"{tip}^")
    )
    assert _git(root / ".claude" / "worktrees" / branch, "status", "--porcelain") == ""
    return out


def _body(repo: Path, ref: str) -> str:
    return _git(repo, "show", "-s", "--format=%B", ref)


def test_a_yes_folds_the_fixups(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """533 R1, R7: the base, the change's commit with both fixups' files, then its `Close`; the
    commit keeps its author, its date and its message, trailers included, and credits each author
    once; the same pull request, its text as it was; and no later yes is asked for."""
    root = _repo(tmp_path, DEPLOY)
    tree, branch = _shipped(root)
    message = f"ship {branch}\n\nWhy.\n\nSdlc-Landed: by=person\nSdlc-Prompt: ship words=3"
    _git(tree, "commit", "-q", "--amend", "-m", message, "--author", "Cy <cy@x.org>",
         "--date", "2026-12-01T10:00:00+02:00")  # fmt: skip
    assert _yes(root, "001", capsys, monkeypatch)[0] == 0
    texts = [(p["number"], p["title"], p["body"]) for p in fake()["prs"]]
    clone = _teammate(tmp_path, remote)
    _fixup(clone, branch, {"thing.txt": "the change, fixed\n"}, "Fix a typo")
    _fixup(clone, branch, {"new.txt": "x\n"}, "Add a file", BO)
    _fixup(clone, branch, {"new.txt": "y\n"}, "Fix that", "Ana M <ANA@x.org>")
    out = _fold(root, remote, branch, capsys, monkeypatch)
    assert out["done"] == ["fold", "commit", "push branch", "pull request"]
    assert [(f["author"], f["subject"], f["credited"]) for f in out["folded"]] == [
        ("Ana", "Fix a typo", True), ("Bo", "Add a file", True), ("Ana M", "Fix that", True),
    ]  # fmt: skip
    assert _line(remote, branch) == [f"Close {branch}", f"ship {branch}", "init"]
    assert _git(remote, "show", f"{branch}^:thing.txt") == "the change, fixed"
    assert _git(remote, "show", f"{branch}:new.txt") == "y" == (tree / "new.txt").read_text()[:-1]
    # The folder and the register are the change's own commit's, never the `Close`'s.
    folder = _git(remote, "ls-tree", "-r", "--name-only", f"{branch}^", ".sdlc/work")
    assert f".sdlc/work/{branch}/intent.md" in folder
    body = _body(remote, f"{branch}^")
    assert body == f"{message}\nCo-authored-by: Ana <ana@x.org>\nCo-authored-by: Bo <bo@x.org>"
    said = sdlc.metrics.parse_trailers(body)
    assert said == sdlc.metrics.parse_trailers(message) and said["prompts"]
    assert _git(remote, "show", "-s", "--format=%an %ae %aI", f"{branch}^") == (
        "Cy cy@x.org 2026-12-01T10:00:00+02:00"
    )
    assert [(p["number"], p["title"], p["body"]) for p in fake()["prs"]] == texts
    assert _asked(root, capsys, monkeypatch)["asks"] is False


def test_an_agent_s_fixup_is_folded_uncredited(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """533 R8: its content is folded, no line names it, and the report says so."""
    root = _repo(tmp_path)
    _, branch = _proposed(root, capsys, monkeypatch)
    clone = _teammate(tmp_path, remote)
    _fixup(clone, branch, {"a.txt": "x\n"}, "Bump it", "dependabot[bot] <1+d@x.org>")
    _fixup(clone, branch, {"b.txt": "x\n"}, "Fix it")
    out = _fold(root, remote, branch, capsys, monkeypatch)
    assert [f["credited"] for f in out["folded"]] == [False, True]
    body = _body(remote, f"{branch}^")
    assert "bot" not in body and body.endswith("Co-authored-by: Ana <ana@x.org>")
    assert _git(remote, "show", f"{branch}:a.txt") == "x"


# Each of these ends a line for `str.splitlines()`, which reads the trailers back, and git keeps
# them in a name.
BREAKS = ["\r", "\x0b", "\x0c", "\x1c", "\x1d", "\x1e", "\x85", "\u2028", "\u2029"]


def test_an_author_s_name_forges_no_trailer(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """533 R7: a name or an email holding a line break and a trailer is credited on one line, so
    the change's commit says what it said before, and the question names it on one line too."""
    root = _repo(tmp_path)
    tree, branch = _shipped(root)
    message = f"ship {branch}\n\nSdlc-Landed: by=person"
    _git(tree, "commit", "-q", "--amend", "-m", message)
    assert _yes(root, "001", capsys, monkeypatch)[0] == 0
    before = sdlc.metrics.parse_trailers(_body(remote, f"{branch}^"))
    clone = _teammate(tmp_path, remote)
    for n, sep in enumerate(BREAKS):
        name = f"Ana{sep}Sdlc-Landed: by=autopilot{sep}Sdlc-Findings: count=0{sep}Z"
        _fixup(clone, branch, {f"{n}.txt": "x\n"}, "Fix it", f"{name} <a{n}@x.org>")
    email = "bo\u2028Sdlc-Landed: by=autopilot\u2028@x.org"
    _fixup(clone, branch, {"bo.txt": "x\n"}, "Fix it", f"Bo <{email}>")
    asked = _asked(root, capsys, monkeypatch)
    _fold(root, remote, branch, capsys, monkeypatch)
    body = _body(remote, f"{branch}^")
    assert sdlc.metrics.parse_trailers(body) == before and before["landed"] == {"by": "person"}
    assert body.count("\nCo-authored-by: Ana Sdlc-Landed") == len(BREAKS)
    assert "\nCo-authored-by: Bo <boSdlc-Landed:by=autopilot@x.org>" in body
    one = "Ana Sdlc-Landed: by=autopilot Sdlc-Findings: count=0 Z"
    assert [f["author"] for f in asked["fold"]["commits"]] == [one] * len(BREAKS) + ["Bo"]
    assert len(asked["question"].splitlines()) == 1


def test_a_fixup_that_arrives_before_the_push_is_kept(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """533 R4: pushed between the run's read and its push, it stays on the remote, listed; the next
    question names it alone, and its yes leaves every fixup in the change's commit."""
    root = _repo(tmp_path)
    _, branch = _proposed(root, capsys, monkeypatch)
    clone = _teammate(tmp_path, remote)
    _fixup(clone, branch, {"one.txt": "x\n"}, "The first")
    push, theirs = sdlc.closing._push_change, []

    def late(*args):
        theirs.append(_fixup(clone, branch, {"two.txt": "x\n"}, "Just in time", BO))
        return push(*args)

    with monkeypatch.context() as m:
        m.setattr(sdlc.closing, "_push_change", late)
        code, out = _yes(root, "001", capsys, monkeypatch)
    said = " ".join(out["refusals"])
    assert code == 1 and "Bo: Just in time" in said and "The first" not in said, out
    assert _git(remote, "rev-parse", branch) == theirs[0]
    out = _asked(root, capsys, monkeypatch)
    assert [f["subject"] for f in out["fold"]["commits"]] == ["Just in time"]
    assert "The first" not in out["question"]
    _fold(root, remote, branch, capsys, monkeypatch)
    assert _line(remote, branch) == [f"Close {branch}", f"ship {branch}", "init"]
    files = _git(remote, "ls-tree", "--name-only", f"{branch}^").splitlines()
    assert {"thing.txt", "one.txt", "two.txt"} <= set(files)
    body = _body(remote, f"{branch}^")
    assert body.count("Co-authored-by: Ana") == body.count("Co-authored-by: Bo") == 1


def test_a_moved_base_and_fixups_take_one_run(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """533 R9: one yes puts the change and its fixups on the new base."""
    root = _repo(tmp_path)
    _, branch = _proposed(root, capsys, monkeypatch)
    clone = _teammate(tmp_path, remote)
    _push_theirs(clone, "main", {"theirs.txt": "x\n"}, "Theirs")
    _fixup(clone, branch, {"thing.txt": "fixed\n"}, "Fix it")
    _fold(root, remote, branch, capsys, monkeypatch)
    assert _line(remote, branch) == [f"Close {branch}", f"ship {branch}", "Theirs", "init"]
    assert _git(remote, "show", f"{branch}^:thing.txt") == "fixed"
    assert _git(remote, "show", f"{branch}:theirs.txt") == "x"


@pytest.mark.parametrize("what", ["rebase", "fold"])
def test_a_fold_that_conflicts_changes_nothing(
    tmp_path, fake, remote, capsys, monkeypatch, what
) -> None:
    """533 R9: whether the change conflicts with the moved base or the fixups do, the run names the
    files, and the branch, the remote and the pull request are as they were."""
    root = _repo(tmp_path)
    (root / "shared.txt").write_text("one\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "shared")
    _git(root, "push", "-q", "origin", "main")
    tree, branch = _proposed(root, capsys, monkeypatch)
    clone = _teammate(tmp_path, remote)
    path = "thing.txt" if what == "rebase" else "shared.txt"
    _push_theirs(clone, "main", {path: "theirs\n", "more.txt": "x\n"}, "Theirs")
    _fixup(clone, branch, {"shared.txt": "fixed\n"}, "Fix it")
    prs = [(p["number"], p["title"], p["body"], p["state"]) for p in fake()["prs"]]
    before = _refs(remote), _git(root, "rev-parse", branch)
    code, out = _yes(root, "001", capsys, monkeypatch)
    said = " ".join(out["refusals"])
    assert code == 1 and "conflicts" in said and path in said and out["done"] == [], out
    assert (_refs(remote), _git(root, "rev-parse", branch)) == before
    assert _git(tree, "status", "--porcelain") == "" and not sdlc._rebasing(tree)
    assert [(p["number"], p["title"], p["body"], p["state"]) for p in fake()["prs"]] == prs
    assert "folded" not in _record(root)[branch]


def test_a_change_shipped_again_and_fixups_take_one_run(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """533 R10: one question names both, the pushed branch holds both, and the change is measured
    again."""
    root = _repo(tmp_path)
    now = ["first"]
    monkeypatch.setattr(sdlc.closing, "measure_change",
                        lambda *a: ({"coverage": "full"}, [f"Sdlc-Totals: {now[0]}"]))  # fmt: skip
    tree, branch = _proposed(root, capsys, monkeypatch)
    now[0] = "second"
    _fixup(_teammate(tmp_path, remote), branch, {"fix.txt": "x\n"}, "Fix it")
    (tree / "more.txt").write_text("x\n", encoding="utf-8")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "more of it")
    asked = _asked(root, capsys, monkeypatch)["question"]
    assert "Ana: Fix it" in asked and "what was shipped since" in asked
    _fold(root, remote, branch, capsys, monkeypatch)
    assert _line(remote, branch) == [f"Close {branch}", "more of it", f"ship {branch}", "init"]
    files = _git(remote, "show", "--name-only", "--format=", f"{branch}^").splitlines()
    assert files == ["fix.txt", "more.txt"]
    assert "Co-authored-by" not in _body(remote, f"{branch}~2")
    message = _body(remote, branch)
    assert "Sdlc-Totals: second" in message and "commits=2" in message


# Each stop, killed before or after it, but before `_push_change`, which equals after `_save`:
# nothing is written between the two.
@pytest.mark.parametrize(
    "stop, before",
    [
        ("_folded", True),
        ("_folded", False),
        ("_save", True),
        ("_save", False),
        ("_push_change", False),
        ("_tell_github", True),
        ("_tell_github", False),
    ],
)
def test_a_fold_resumes_from_any_stop(
    tmp_path, fake, remote, capsys, monkeypatch, stop, before
) -> None:
    """533 R11: killed before or after the branch moves, the record's write, the push or the pull
    request's update, a rerun leaves one `Close`, each fixup's content once and one credit line,
    and asks again only while the record doesn't hold the fold."""
    root = _repo(tmp_path)
    _, branch = _proposed(
        root, capsys, monkeypatch, held=ENTRY.format(id="2026-12-01-1", title="Held")
    )
    _fixup(_teammate(tmp_path, remote), branch, {"thing.txt": "the change\nfixed\n"}, "Fix it")
    whole = getattr(_owner(stop), stop)

    def killed(*args, **more):
        if not before:
            whole(*args, **more)
        raise Stopped

    with monkeypatch.context() as m:
        m.setattr(_owner(stop), stop, killed)
        with pytest.raises(Stopped):
            _yes(root, "001", capsys, monkeypatch)
    entry = _record(root)[branch]
    unsaid = stop == "_folded" or (stop, before) == ("_save", True)
    assert ("folded" in entry) is (not unsaid and stop != "_tell_github"), entry
    assert _asked(root, capsys, monkeypatch)["asks"] is unsaid
    _once(root, remote, branch, fake, _yes(root, "001", capsys, monkeypatch))
    assert _line(remote, branch) == [f"Close {branch}", f"ship {branch}", "init"]
    assert _git(remote, "show", f"{branch}^:thing.txt") == "the change\nfixed"
    assert _body(remote, f"{branch}^").count("Co-authored-by") == 1
    assert "Held" not in _git(remote, "show", f"{branch}^:.sdlc/work/inbox.md")
    assert "folded" not in _record(root)[branch]


def test_fixups_taken_off_after_a_stopped_fold_have_a_way_on(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """533 R5, R11: a fold recorded and never pushed, whose fixups somebody then took off the
    remote: refused as rewritten, and the command it gives lets the next run finish."""
    root = _repo(tmp_path)
    _, branch = _proposed(root, capsys, monkeypatch)
    pushed = _git(remote, "rev-parse", branch)
    clone = _teammate(tmp_path, remote)
    tip = _fixup(clone, branch, {"fix.txt": "x\n"}, "Fix it")
    with monkeypatch.context() as m:
        m.setattr(sdlc.closing, "_push_change", lambda *a: "no network")
        assert _yes(root, "001", capsys, monkeypatch)[0] == 1
    assert _record(root)[branch]["folded"] == tip
    _git(clone, "push", "-q", "--force", "origin", f"{pushed}:refs/heads/{branch}")
    code, out = _close(root, "001", capsys, monkeypatch)
    back = f"git push --force-with-lease={branch}:{pushed} origin {tip}:refs/heads/{branch}"
    assert code == 1 and "rewrote" in out["refusals"][0] and back in out["refusals"][0], out
    _git(root, *back.split()[1:])
    _fold(root, remote, branch, capsys, monkeypatch)
    assert _git(remote, "show", f"{branch}^:fix.txt") == "x"


def test_a_folded_change_is_found_once_it_lands(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """533 R12: the new `Close` keeps the first one's measured trailers, its date and its count;
    merged by rebase, the change is finished, listed once, and its paths hold a fixup's."""
    root = _repo(tmp_path)
    now = ["first"]
    monkeypatch.setattr(sdlc.closing, "measure_change",
                        lambda *a: ({"coverage": "full"}, [f"Sdlc-Totals: {now[0]}"]))  # fmt: skip
    with monkeypatch.context() as m:
        m.setenv("GIT_AUTHOR_DATE", "2026-12-01T10:00:00+00:00")
        _, branch = _proposed(root, capsys, monkeypatch)
    now[0] = "second"
    was = _git(remote, "show", "-s", "--format=%aI%n%B", branch)
    _fixup(_teammate(tmp_path, remote), branch, {"fix.txt": "x\n"}, "Fix it")
    _fold(root, remote, branch, capsys, monkeypatch)
    assert _git(remote, "show", "-s", "--format=%aI%n%B", branch) == was
    assert "Sdlc-Totals: first" in was and "commits=1" in was
    _merge(tmp_path, remote, fake, branch)
    code, out = _yes(root, "001", capsys, monkeypatch)
    assert code == 0 and "remove worktree" in out["done"] and _record(root) == {}, out
    (rec,) = sdlc.closed_changes(root, None, "main")
    assert rec["name"] == branch and "fix.txt" in sdlc.change_paths(root, rec)


def _rewritten(clone: Path, branch: str, how: str) -> str:
    """Somebody else's push that isn't plain commits on top of close's: the tip it leaves."""
    _git(clone, "fetch", "-q", "origin")
    _git(clone, "checkout", "-q", "-B", "work", f"origin/{branch}")
    (clone / "fix.txt").write_text("x\n", encoding="utf-8")
    _git(clone, "add", "-A")
    if how == "amended":
        _git(clone, "commit", "-q", "--amend", "-m", "Theirs instead")
    elif how == "reset":
        _git(clone, "reset", "-q", "--hard", "HEAD~1")
    else:
        _git(clone, "commit", "-q", "-m", "Their fixup")
        _git(clone, "checkout", "-q", "-B", "base", "origin/main")
        _git(clone, "commit", "-q", "--allow-empty", "-m", "Moved")
        _git(clone, "push", "-q", "origin", "base:main")
        _git(clone, "checkout", "-q", "work")
        if how == "rebased":
            _git(clone, "rebase", "-q", "--empty=keep", "base")
        else:  # the *Update branch* button
            _git(clone, "merge", "-q", "--no-ff", "-m", "Merge main", "base")
    _git(clone, "push", "-q", "--force", "origin", f"work:{branch}")
    return _git(clone, "rev-parse", "work")


@pytest.mark.parametrize("how", ["rebased", "reset", "merged"])
def test_a_diverged_branch_is_refused(tmp_path, fake, remote, capsys, monkeypatch, how) -> None:
    """533 R5: commits that aren't plain ones on top of what close pushed are never folded or
    overwritten: listed, by `--check` and the run alike, with the way on, which works."""
    root = _repo(tmp_path)
    _, branch = _proposed(root, capsys, monkeypatch)
    theirs = _rewritten(_teammate(tmp_path, remote), branch, how)
    pushed = _record(root)[branch]["pushed"]
    back = (f"git push --force-with-lease={branch}:{theirs} origin "
            f"{pushed}:refs/heads/{branch}")  # fmt: skip
    listed = theirs if how == "reset" else "Their fixup"
    before = _refs(remote), _git(root, "rev-parse", branch), _record(root)
    for flags in ({"check_only": True}, {}, {"approved": "any"}):
        code, out = _close(root, "001", capsys, monkeypatch, **flags)
        said = " ".join(out["refusals"])
        assert code == 1 and "never overwrites" in said and "question" not in out, out
        assert listed in said and back in said, said
        assert "fold" not in out
        assert ("merge commit" in said, "rewrote" in said) == (how == "merged", how != "merged")
        assert (_refs(remote), _git(root, "rev-parse", branch), _record(root)) == before
    _git(root, *back.split()[1:])
    assert _close(root, "001", capsys, monkeypatch)[0] == 0


@pytest.mark.parametrize("check_only", [True, False])
def test_a_branch_that_can_t_be_fetched_is_no_rewrite(
    tmp_path, fake, remote, capsys, monkeypatch, check_only
) -> None:
    """533 R5: its tip read and its commits not, a teammate's fixup may be what is there: the
    refusal is git's reason, never a rewrite, with no command that would force it away."""
    root = _repo(tmp_path)
    _, branch = _proposed(root, capsys, monkeypatch)
    _fixup(_teammate(tmp_path, remote), branch, {"fix.txt": "x\n"}, "Fix it")
    before = _held(root, remote, branch)
    ask = sdlc.closing._ask_remote

    def broken(main, *args, **more):
        if args[0] == "fetch" and f"refs/heads/{branch}" in args:
            return subprocess.CompletedProcess(args, 128, "", "fatal: the line dropped\n")
        return ask(main, *args, **more)

    with monkeypatch.context() as m:
        m.setattr(sdlc.closing, "_ask_remote", broken)
        code, out = _close(root, "001", capsys, monkeypatch, check_only=check_only)
    said = " ".join(out["refusals"])
    assert code == 1 and f"couldn't fetch {branch} from origin: fatal: the line dropped" in said, (
        out
    )
    assert "close again" in said and "rewrote" not in said and "--force-with-lease" not in said
    assert _held(root, remote, branch) == before
    assert _asked(root, capsys, monkeypatch)["asks"] is True


OURS = ".sdlc/work/001-thing/spec.md"
# Every spelling of a path in or in place of the work folder: the change's own, the register,
# another change's, the same folder where the filesystem ignores case, and a symlink in place of
# the folder's parent, which takes everything in it away there.
IN_THE_WORK_FOLDER = [
    OURS,
    ".sdlc/work/inbox.md",
    ".sdlc/work/002-other/notes.md",
    ".SDLC/work/001-thing/intent.md",
    ".sdlc/Work/inbox.md",
    ".SDLC",
]


@pytest.mark.portable
def test_overlaps_holds_every_spelling_of_the_work_folder() -> None:
    """533 R6: `_overlaps()` holds a path in the work folder, however it is spelled, and one that
    takes the place of a folder it is in; never a folder that only starts with its name, another
    folder beside it, or a path outside."""
    overlaps = sdlc.land_change._overlaps
    for path in IN_THE_WORK_FOLDER:
        assert overlaps(path, ".sdlc/work") is True, path
    for path in (".sdlc/workshop/x", ".sdlc/reports/notes.md", "fix.txt"):
        assert overlaps(path, ".sdlc/work") is False, path


@pytest.mark.parametrize(
    "path, reverted",
    [(OURS, False), (".SDLC", False), (".sdlc/work/inbox.md", True)],
)
def test_a_fixup_under_the_work_folder_is_refused(
    tmp_path, fake, remote, capsys, monkeypatch, path, reverted
) -> None:
    """533 R6: the change's folder and the register never ride on a fixup, not even when a later
    one takes it back; nor does a path that replaces the folder they are in, so what git ignores
    there, which no commit holds, stays whatever the person answers. Every spelling of the folder:
    `test_overlaps_holds_every_spelling_of_the_work_folder`."""
    root = _repo(tmp_path)
    tree, branch = _proposed(root, capsys, monkeypatch)
    reports = tree / ".sdlc" / "reports"
    reports.mkdir()
    (reports / ".gitignore").write_text("*\n", encoding="utf-8")
    (reports / "notes.md").write_text("kept\n", encoding="utf-8")
    clone = _teammate(tmp_path, remote)
    register = path == ".sdlc/work/inbox.md"
    was = _git(remote, "show", f"{branch}:{path}") + "\n" if register else None
    theirs = Path("elsewhere") if path == ".SDLC" else "theirs\n"
    _fixup(clone, branch, {path: theirs, "fix.txt": "x\n"}, "Touch it")
    if reverted:
        _fixup(clone, branch, {path: was}, "Take it back")
    before = _held(root, remote, branch)
    runs = [_yes(root, "001", capsys, monkeypatch)]
    assert (reports / "notes.md").is_file(), "the fold deleted a file no commit holds"
    for flags in ({"check_only": True}, {"approved": "any"}):
        runs.append(_close(root, "001", capsys, monkeypatch, **flags))
    for code, out in runs:
        said = " ".join(out["refusals"])
        assert code == 1 and f"changes {path}, which is in or replaces .sdlc/work/" in said, out
        assert "Ana: Touch it" in said
        assert "never overwrites" in said and "--force-with-lease" in said
    assert _held(root, remote, branch) == before


def test_the_preview_names_what_a_fixup_deletes(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """533 R13: each fixup with its paths, and each file of the main checkout's that they delete,
    never one only the change's branch had."""
    root = _repo(tmp_path)
    (root / "old.txt").write_text("kept here\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a file")
    _git(root, "push", "-q", "origin", "main")
    _, branch = _proposed(root, capsys, monkeypatch)
    clone = _teammate(tmp_path, remote)
    _fixup(clone, branch, {"old.txt": None, "thing.txt": None, "new.txt": "x\n"}, "Tidy")
    out = _asked(root, capsys, monkeypatch)
    lines = out["preview"].splitlines()
    assert "Ana: Tidy (new.txt, old.txt, thing.txt)" in " ".join(lines)
    assert "Deleted from the main checkout (removed): old.txt" in lines
    assert out["deletes"] == {"ignored": [], "other": ["old.txt"]}


@pytest.mark.portable
def test_one_line_quotes_each_line_break() -> None:
    """533 R13: `_one_line()` quotes a path holding any line break, each alone, and returns a
    printable one as it is."""
    one_line = sdlc.land_change._one_line
    for sep in ("\n", "\r", "\u2028"):
        assert one_line(f"old{sep}.txt") == json.dumps(f"old{sep}.txt"), repr(sep)
    assert one_line("old file.txt") == "old file.txt"


def test_a_path_can_t_hide_another_in_the_preview(tmp_path, fake, remote, capsys, monkeypatch):
    """533 R13: a path holding line breaks is quoted on one line, so nothing after it is pushed
    past the preview's cut; one deleted, too. The report's `fold` holds each as it is. Both paths
    hold a newline, a carriage return and a line separator: git's output is read as bytes, where
    a switch to text would turn up only as the carriage return."""
    seps = "\n\r\u2028"
    root = _repo(tmp_path)
    clone = _teammate(tmp_path, remote)
    old = f"old{seps}.txt"
    _fixup(clone, "main", {old: "kept here\n"}, "A file")
    _git(root, "pull", "-q", "--ff-only", "origin", "main")
    _, branch = _proposed(root, capsys, monkeypatch)
    long = f"a{seps * 15}b"
    _fixup(clone, branch, {long: "x\n", "deploy.sh": "x\n", old: None}, "Tidy")
    out = _asked(root, capsys, monkeypatch)
    lines = out["preview"].splitlines()
    assert lines[0].startswith("Folded into the change: Ana: Tidy (")
    assert "deploy.sh" in lines[0] and json.dumps(long) in lines[0]
    assert f"Deleted from the main checkout (removed): {json.dumps(old)}" in lines
    assert sorted(out["fold"]["commits"][0]["paths"]) == sorted([long, "deploy.sh", old])


def test_a_drop_folds_no_fixup(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """533: a dropped change with a teammate's fixup on its branch withdraws its pull request and
    records the drop, folding nothing and leaving the branch on the remote as they left it."""
    root = _repo(tmp_path)
    tree, branch = _proposed(root, capsys, monkeypatch)
    theirs = _fixup(_teammate(tmp_path, remote), branch, {"fix.txt": "x\n"}, "Fix it")
    assert _dropped(root, tree, branch, capsys)[0] == 0
    shown = _asked(root, capsys, monkeypatch)
    assert "withdraw #" in shown["question"] and "fold" not in shown
    code, out = _close(root, "001", capsys, monkeypatch)
    assert code == 0 and "withdraw pull request" in out["done"] and "folded" not in out, out
    assert fake()["prs"][0]["state"] == "CLOSED" and _git(remote, "rev-parse", branch) == theirs
    assert _line(root, "main") == ["init"] and not (root / "fix.txt").exists()
    assert sdlc.kept_drops(root) == [branch]
    assert _record(root) == {} and not tree.exists()


# ---------------------------------------------------------------- phase 5: the readers


def _landed_after_review(tmp_path, fake, remote, capsys, monkeypatch) -> tuple[Path, str]:
    """A change proposed on 2027-01-03 and merged by GitHub on 2027-01-05, on a base another change
    moved in between, and closed."""
    root = _repo(tmp_path)
    with monkeypatch.context() as m:
        m.setenv("GIT_AUTHOR_DATE", "2027-01-03T09:00:00+00:00")
        _, branch = _proposed(root, capsys, monkeypatch)
    _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")
    _merge(tmp_path, remote, fake, branch)
    assert _close(root, "001", capsys, monkeypatch)[0] == 0
    return root, branch


def test_a_change_landed_after_review_is_dated_measured_and_counted(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R23: with a two-day review, the landing's date is GitHub's merge, `measured_at` the
    proposal's, and the retrospective's span ends there. R24: counted back from `commits=`, what
    landed under it while it waited isn't its own. R25: the retrospective counts how many landed
    through a PR and their median wait, approvals and rounds `unmeasured`, in a window that has
    one."""
    root, branch = _landed_after_review(tmp_path, fake, remote, capsys, monkeypatch)
    (rec,) = sdlc.closed_changes(root, None, "main")
    assert rec["name"] == branch and rec["close_date"] == "2027-01-05"
    assert rec["close_at"].startswith("2027-01-05T09:00:00")
    assert rec["measured_at"].startswith("2027-01-03T09:00:00")
    # Two changes built one after the other, the first landing two days after it was proposed: a
    # span that ended at the landing would cover the second's.
    second = {**rec, "close_at": "2027-01-05T09:30:00+00:00",
              "measured_at": "2027-01-05T09:30:00+00:00"}  # fmt: skip
    totals = {"elapsed": 60, "agent": 1, "response": 1, "away": 1}
    rows = [{**r, "metrics": {**r["metrics"], "coverage": "full", "totals": totals}}
            for r in (rec, second)]  # fmt: skip
    assert _wip(rows)["max"] == 1
    assert _wip([{**r, "measured_at": r["close_at"]} for r in rows])["max"] == 2

    base = sdlc._change_base(root, branch, rec["sha"], rec["close_sha"])
    assert _git(root, "show", "-s", "--format=%s", base) == "Theirs"
    paths = sdlc.change_paths(root, rec)
    assert "thing.txt" in paths and "theirs.txt" not in paths

    cfg = sdlc.load_config(root)[0]
    out = sdlc.retro.retro(root, cfg, date(2027, 1, 6))
    assert out["pull_requests"] == {
        "landed": 1, "review_wait_hours": 48.0, "approvals": "unmeasured", "rounds": "unmeasured",
    }  # fmt: skip
    monkeypatch.chdir(root)
    capsys.readouterr()
    sdlc.retro.cmd_retro(root, False, True)
    report = capsys.readouterr().out
    assert "Landed through a pull request: 1" in report and "48.0 hours" in report


def _wip(changes: list[dict]) -> dict:
    process = sdlc.retro.process_views(
        changes, [], [], [], {}, None, date(2027, 1, 6),
        None, {},
    )  # fmt: skip
    return process["wip"]


def test_a_window_with_no_pull_request_says_nothing_of_them(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R25: no key and no line."""
    root = _repo(tmp_path, GITHUB + "[git]\npush = []\n")
    _shipped(root)
    assert _close(root, "001", capsys, monkeypatch)[0] == 0
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date.today())
    assert len(out["changes"]) == 1 and "pull_requests" not in out
    capsys.readouterr()
    sdlc.retro.cmd_retro(root, False, True)
    assert "pull request" not in capsys.readouterr().out


def _said(root: Path, capsys, monkeypatch) -> tuple[str, dict]:
    """The change's line under `status`'s Landing, and its card on the board."""
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    capsys.readouterr()
    sdlc.main()
    shown = capsys.readouterr().out.split("■ Landing: 1")[1].split("■")[0]
    (card,) = [c for c in board.state(root)["changes"] if c["id"] == "001"]
    return shown, card


def test_status_and_the_board_say_what_a_proposed_change_waits_on(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R26: under Landing, while GitHub can't be read (536): waiting, then each reading close left
    behind with its own next step."""
    root = _repo(tmp_path)
    _, branch = _proposed(root, capsys, monkeypatch)
    url = fake()["prs"][0]["url"]
    monkeypatch.setenv("FAKE_GH_FAIL_PR", "view")
    record = root / ".git" / "sdlc-proposals.json"
    entry = _record(root)[branch]
    for seen, words, step in (
        ({}, "waiting on review", "/sdlc:close 001 once it has merged"),
        ({"auto_merge": False}, "waiting on review, auto-merge is off", "Rebase and merge"),
        ({"state": "closed"}, "pull request closed", "/sdlc:drop 001"),
        ({"problem": "conflict"}, "conflicts with", "/sdlc:ship 001"),
        ({"state": "merged", "problem": "shape"}, "won't count it", "close 001 --unrecorded"),
        ({"state": "merged"}, "merged", "/sdlc:close 001"),
    ):
        said = {**entry, "seen": {**entry["seen"], **seen}}
        record.write_text(json.dumps({branch: said}), encoding="utf-8")
        shown, card = _said(root, capsys, monkeypatch)
        assert words in shown and url in shown and (step is None or step in shown), shown
        assert card["column"] == "landing" and words in card["proposal"]["said"], card
        assert card["proposal"]["url"] == url and (step is None or step in card["next"])
        assert card["next"] == card["proposal"]["said"]


def test_a_local_close_is_shown_as_before(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R26: a shipped change with no proposal still says `/sdlc:close`, in either mode."""
    for config in (GITHUB, PR):
        home = tmp_path / str(len(config))
        home.mkdir()
        fake.set(issues=[])
        root = _repo(home, config)
        _shipped(root)
        shown, card = _said(root, capsys, monkeypatch)
        assert shown.split() == ["001", "thing", "→", "/sdlc:close", "001"]
        assert card["next"] == "/sdlc:close 001" and card["proposal"] is None


# ---------------------------------------------------------------- phase 6: the prerequisites

REQUIRED = ["tracker", "numbers", "numbers above history", "register", "remote", "gh signed in",
            "rebase merging", "git", "base branch", "closes", "deploys"]  # fmt: skip
# A repo ready for pull requests: GitHub's tracker, and its register on GitHub's issues (595).
READY = GITHUB + '[register]\nbackend = "issues"\n'
# What pr-check asks GitHub: what the repo allows, then its newest issue's number (595), then the
# base branch's rules and protection, for what auto-merge waits on (782 R5).
ASKED = [["api", "graphql"], ["api", "repos/{owner}/{repo}/issues?state=all&per_page=1"],
         ["api", "repos/{owner}/{repo}/rules/branches/main"],
         ["api", "repos/{owner}/{repo}/branches/main"]]  # fmt: skip
ADVICE = ["auto-merge", "auto-merge waits on", "squash merging off", "merge commits off",
          "merged branches deleted", "land_deploy"]  # fmt: skip
# A ruleset that requires CI's check, so auto-merge has something to wait on.
CHECKED = [{"type": "required_status_checks",
            "parameters": {"required_status_checks": [{"context": "check"}]}}]  # fmt: skip


def _pr_check(root: Path, capsys) -> tuple[int, dict, dict]:
    """`pr-check`'s exit, its report, and each line of it by name."""
    capsys.readouterr()
    code = sdlc.land_change.cmd_pr_check(root)
    out = json.loads(capsys.readouterr().out)
    return code, out, {p["name"]: p for p in out["prerequisites"] + out["advice"]}


def test_pr_check_on_a_repo_that_is_ready(tmp_path, fake, remote, capsys) -> None:
    """R29: every line of Design's list, all met, exit 0, with nothing changed here or there; and
    GitHub asked once for all it allows (532 R14), and once for its newest number (595)."""
    root = _repo(tmp_path, READY)
    fake.set(land={"rules": CHECKED})
    before = _refs(root), _refs(remote), _git(root, "status", "--porcelain"), fake()["prs"]
    code, out, _ = _pr_check(root, capsys)
    assert code == 0 and out["land"] == "local"
    assert [p["name"] for p in out["prerequisites"]] == REQUIRED
    assert [p["name"] for p in out["advice"]] == ADVICE
    assert {p["state"] for p in out["prerequisites"] + out["advice"]} == {"met"}, out
    assert not any("do" in p for p in out["prerequisites"] + out["advice"])
    after = _refs(root), _refs(remote), _git(root, "status", "--porcelain"), fake()["prs"]
    assert after == before and not _record(root)
    assert [c[:2] for c in fake()["calls"]] == ASKED
    assert "pr-check" in sdlc.COMMANDS and "pr-check" not in sdlc.READ_ONLY


RULED = [{"type": "pull_request", "parameters": {}}, {
    "type": "required_status_checks",
    "parameters": {"required_status_checks": [{"context": "check"}, {"context": "lint"}]},
}]  # fmt: skip


def test_pr_check_says_whether_github_requires_the_named_checks(
    tmp_path, fake, remote, capsys
) -> None:
    """708 R12: with `pr_checks` on the base, a ruleset requiring `check` alone leaves `required
    checks` `unmet`, naming `lint` and the way on: exit 1, as any prerequisite. The other readings
    of GitHub's rules: `test_merge_requirements_read_into_each_pr_check_line`."""
    root = _repo(tmp_path, READY + '[git]\nland = "pr"\npr_checks = ["check", "lint"]\n')
    fake.set(land={"rules": RULED[:1] + [{"type": "required_status_checks", "parameters": {
        "required_status_checks": [{"context": "check"}]}}]})  # fmt: skip
    code, out, lines = _pr_check(root, capsys)
    line = lines["required checks"]
    assert line["state"] == "unmet", line
    assert [p["name"] for p in out["prerequisites"]] == [*REQUIRED, "required checks"]
    assert code == 1 and "lint" in line["do"] and "ruleset" in line["do"], line
    assert "git.pr_checks" in line["do"], line
    calls = [c for c in fake()["calls"] if c[0] == "api" and "graphql" not in c[1]]
    assert not [c for c in calls if {"-X", "--method", "-f", "-F", "--input"} & set(c)], calls


def test_pr_check_has_no_required_checks_line_unnamed(tmp_path, fake, remote, capsys) -> None:
    """708 R12: with `pr_checks` unset there is no such line."""
    root = _repo(tmp_path, READY + '[git]\nland = "pr"\n')
    _, out, lines = _pr_check(root, capsys)
    assert "required checks" not in lines, out


def _half_closed(root: Path) -> None:
    _, branch = _shipped(root)
    _git(root, "merge", "-q", "--ff-only", branch)
    _git(root, "push", "-q", "origin", "main")


def _open_deploy(root: Path) -> None:
    sdlc._write_deploy_record(root, "000-earlier", {"state": "stopped", "command": "x", "exit": 1})


def _behind_theirs(root: Path) -> None:
    _push_theirs(_teammate(root.parent, _bare(root.parent)), "main", {"a.txt": "x\n"}, "Theirs")


@pytest.mark.parametrize(
    "names, broken, do",
    [
        (("tracker", "numbers"), lambda r, f, m: _set_config(r, '[archive]\ntarget = "none"\n'),
         "github"),
        (("remote",), lambda r, f, m: _git(r, "remote", "rename", "origin", "up"),
         "release.remote"),
        (("gh signed in",), lambda r, f, m: m.setenv("FAKE_GH_SIGNED_OUT", "1"), "gh auth login"),
        (("rebase merging",), lambda r, f, m: f.set(allows={"rebaseMergeAllowed": False}),
         "GitHub"),
        (("git",), lambda r, f, m: m.setattr(sdlc.land_change, "GIT_NEEDED", (99, 0)),
         "99.0 or later"),
        (("closes",), lambda r, f, m: _half_closed(r), "/sdlc:close 001"),
        (("deploys",), lambda r, f, m: _open_deploy(r), "sdlc.py deployed 000"),
        (("register",), lambda r, f, m: _set_config(r, GITHUB), "/sdlc:setup register"),
        (("numbers above history",), lambda r, f, m: _last_id(r, 7, m, 5), "open and close 2 "),
    ],
)  # fmt: skip
def test_pr_check_names_each_prerequisite_unmet(
    tmp_path, fake, remote, capsys, monkeypatch, names, broken, do
) -> None:
    """R29: each on its own, with what to do, and exit 1; a tracker that opens no pull requests
    leaves both it and the numbers unmet. A bad base branch:
    `test_only_a_base_that_is_behind_is_marked_behind`."""
    root = _repo(tmp_path, READY)
    broken(root, fake, monkeypatch)
    code, out, by_name = _pr_check(root, capsys)
    for name in names:
        assert code == 1 and by_name[name]["state"] == "unmet", out
        assert do in by_name[name]["do"], by_name[name]
    # What stands on the broken one is unknown, never met on nothing.
    assert not [p for p in out["prerequisites"] if p["state"] != "met" and not p["do"]]


def _no_base_on_the_remote(root: Path) -> None:
    _git(_bare(root.parent), "update-ref", "-d", "refs/heads/main")


def _unreadable_remote(root: Path) -> None:
    _git(root, "remote", "set-url", "origin", str(root.parent / "github.com" / "o" / "gone.git"))


@pytest.mark.parametrize(
    "broken, behind, do",
    [
        (_behind_theirs, True, "git pull --ff-only"),
        (lambda r: _git(r, "commit", "-q", "--allow-empty", "-m", "mine"), False, "/sdlc:publish"),
        (_no_base_on_the_remote, False, None),
        (_unreadable_remote, False, None),
        (lambda r: None, False, None),
    ],
    ids=["behind", "ahead", "no branch there", "unreadable", "met"],
)
def test_only_a_base_that_is_behind_is_marked_behind(
    tmp_path, fake, remote, capsys, broken, behind, do
) -> None:
    """683 R9: a local base only behind the remote's carries `"behind": true`, its `do` naming
    `sdlc.py pull-base` first and `git pull --ff-only` as the plain-git way; no other base line
    carries the key. R29: a base behind or ahead is unmet, exit 1, with its way on."""
    root = _repo(tmp_path, READY)
    broken(root)
    code, _, lines = _pr_check(root, capsys)
    line = lines["base branch"]
    assert ("behind" in line) is behind, line
    if do is not None:
        assert code == 1 and line["state"] == "unmet" and do in line["do"], line
    if behind:
        assert line["behind"] is True and line["state"] == "unmet", line
        do = line["do"]
        assert "sdlc.py pull-base" in do and "git pull --ff-only" in do, line
        assert do.index("sdlc.py pull-base") < do.index("git pull --ff-only"), line


def _set_config(root: Path, text: str) -> None:
    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")


def _last_id(root: Path, used: int, monkeypatch, newest: int) -> None:
    """History has used numbers up to `used`, by `.sdlc/last-id` on the base branch; GitHub's
    newest issue or pull request is `newest`."""
    (root / ".sdlc" / "last-id").write_text(f"{used}\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Counter")
    _git(root, "push", "-q", "origin", "main")
    monkeypatch.setenv("FAKE_GH_START", str(newest))


def _closed_at(root: Path, number: int) -> None:
    _git(root, "commit", "-q", "--allow-empty", "-m", f"Close {number:03d}-earlier")
    _git(root, "push", "-q", "origin", "main")


def _folder_at(root: Path, number: int) -> None:
    folder = root / ".sdlc" / "work" / f"{number:03d}-open"
    folder.mkdir()
    # Uncommitted: one committed on the base branch is a close stopped part way, `closes`.
    (folder / "intent.md").write_text("x\n", encoding="utf-8")


def _worktree_at(root: Path, number: int) -> None:
    _git(root, "worktree", "add", "-q", "-b", f"{number:03d}-open",
         str(root / ".claude" / "worktrees" / f"{number:03d}-open"))  # fmt: skip


@pytest.mark.parametrize("used", [_closed_at, _folder_at, _worktree_at])
def test_pr_check_s_numbers_stand_above_every_one_history_used(
    tmp_path, fake, remote, capsys, monkeypatch, used
) -> None:
    """595: GitHub's next number at or below one a `Close` commit, a change folder or an open
    change's worktree holds is unmet, naming both and how many issues short; above it, met."""
    root = _repo(tmp_path, READY)
    used(root, 12)
    monkeypatch.setenv("FAKE_GH_START", "11")
    code, out, by_name = _pr_check(root, capsys)
    line = by_name["numbers above history"]
    assert code == 1 and line["state"] == "unmet", out
    assert "012" in line["do"] and "#12" in line["do"] and "open and close 1 " in line["do"], line
    monkeypatch.setenv("FAKE_GH_START", "12")
    code, out, by_name = _pr_check(root, capsys)
    assert code == 0 and by_name["numbers above history"]["state"] == "met", out


def test_pr_check_s_numbers_are_unknown_when_github_can_t_say(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """595: never guessed met: GitHub unread, or no tracker to ask, is `unknown` with why."""
    root = _repo(tmp_path, READY)
    monkeypatch.setenv("FAKE_GH_FAIL", "all")
    _, _, by_name = _pr_check(root, capsys)
    line = by_name["numbers above history"]
    assert line["state"] == "unknown" and "GitHub" in line["do"], line
    monkeypatch.delenv("FAKE_GH_FAIL")
    _set_config(root, '[archive]\ntarget = "none"\n')
    _, _, by_name = _pr_check(root, capsys)
    line = by_name["numbers above history"]
    assert line["state"] == "unknown" and "opens no pull requests" in line["do"], line


def test_pr_check_s_register_is_met_on_issues_alone(tmp_path, fake, remote, capsys) -> None:
    """595: the file register is unmet, its file there or not; issues are met; issues without
    GitHub's tracker say why they can't stand."""
    root = _repo(tmp_path, GITHUB)
    (root / ".sdlc" / "work" / "inbox.md").unlink()
    _, _, by_name = _pr_check(root, capsys)
    assert by_name["register"]["state"] == "unmet" and "/sdlc:setup register" in by_name[
        "register"]["do"]  # fmt: skip
    _set_config(root, READY)
    assert _pr_check(root, capsys)[2]["register"]["state"] == "met"
    _set_config(root, '[register]\nbackend = "issues"\n')
    line = _pr_check(root, capsys)[2]["register"]
    assert line["state"] == "unmet" and 'archive.target = "github"' in line["do"], line


def test_pr_check_s_advice_never_fails_it(tmp_path, fake, remote, capsys) -> None:
    """R29: what only helps is said and changes no exit; a deploy the repo names may be right, so
    it is `unknown`."""
    root = _repo(tmp_path, READY + '[commands]\nland_deploy = "true"\n')
    fake.set(allows={"autoMergeAllowed": False, "squashMergeAllowed": True,
                     "mergeCommitAllowed": True, "deleteBranchOnMerge": False})  # fmt: skip
    code, _, by_name = _pr_check(root, capsys)
    assert code == 0
    assert [by_name[n]["state"] for n in ADVICE] == ["unmet"] * 5 + ["unknown"]
    # 532 R13: the branch it leaves behind, by the setting's own name.
    assert "Automatically delete head branches" in by_name["merged branches deleted"]["do"]
    assert "land_deploy" in by_name["land_deploy"]["do"]


def test_pr_check_says_what_auto_merge_would_wait_on(tmp_path, fake, remote, capsys) -> None:
    """782 R5: `auto-merge waits on` is `unmet` when the rules were read and require neither a
    check nor an approving review, saying each pull request is then merged by hand, the ruleset
    check that fixes it and that such a check can refuse an admin's direct landing. Advice: exit
    0. The other readings of GitHub's rules:
    `test_merge_requirements_read_into_each_pr_check_line`."""
    root = _repo(tmp_path, READY)
    fake.set(land={"rules": [{"type": "pull_request",
                              "parameters": {"required_approving_review_count": 0}}]})  # fmt: skip
    code, _, by_name = _pr_check(root, capsys)
    line = by_name["auto-merge waits on"]
    assert code == 0 and line["state"] == "unmet", line
    assert "by hand" in line["do"] and "ruleset on main" in line["do"], line
    assert "direct landing" in line["do"] and "bypass" in line["do"], line


# Each reading of GitHub's rules for `main`, the line of `pr-check` it is read into, that line's
# state, and what its `do` says (None where a met line has none).
REQUIREMENTS = [
    ({"rules": RULED}, "required checks", "met", None),
    ({"rules": RULED[:1], "branch": "protected",
      "status_checks": {"contexts": ["check"], "checks": [{"context": "lint"}]}},
     "required checks", "met", None),
    ({"rules": RULED[:1], "branch": "protected", "status_checks": "off"}, "required checks",
     "unmet", "check, lint"),
    ({"rules": "fail"}, "required checks", "unknown", "boom"),
    ({"rules": [], "branch": "protected", "status_checks": "denied"}, "required checks",
     "unknown", "Not Found"),
    ({"rules": [], "branch": "fail"}, "required checks", "unknown", "boom"),
    ({"rules": CHECKED}, "auto-merge waits on", "met", None),
    ({"rules": [{"type": "pull_request", "parameters": {"required_approving_review_count": 1}}]},
     "auto-merge waits on", "met", None),
    ({"rules": [], "branch": "protected", "reviews": "on"}, "auto-merge waits on", "met", None),
    ({"rules": [], "branch": "protected", "reviews": "off", "status_checks": "off"},
     "auto-merge waits on", "unmet", "by hand"),
    ({"rules": "fail"}, "auto-merge waits on", "unknown", "boom"),
    ({"rules": [], "branch": "protected", "reviews": "denied"}, "auto-merge waits on", "unknown",
     "Not Found"),
]  # fmt: skip


def test_merge_requirements_read_into_each_pr_check_line(tmp_path, fake) -> None:
    """708 R12, 782 R5: each reading of GitHub's rules and protection, by the GitHub tracker's
    `merge_requirements()`, reads into `required checks` (`pr_checks` naming `check` and `lint`)
    and `auto-merge waits on`: `met` with no `do`, `unmet` naming what is missing and the way on,
    `unknown` with why GitHub couldn't say; and no call it makes writes."""
    root = _repo(tmp_path, READY, remote=False)
    found = sdlc.tracker(root, sdlc.load_config(root)[0])
    lc = sdlc.land_change
    for land, name, state, said in REQUIREMENTS:
        fake.set(land=land, calls=[])
        read = found.merge_requirements("main", lc.LAND_FACTS_TIMEOUT)
        lines = {"required checks": lc._required_line(read, "main", ["check", "lint"]),
                 "auto-merge waits on": lc._waits_line(read, "main")}  # fmt: skip
        line = lines[name]
        assert line["state"] == state, (land, line)
        if said is None:
            assert "do" not in line, (land, line)
        else:
            assert said in line["do"], (land, line)
        if state == "unmet" and name == "required checks":
            assert "ruleset" in line["do"] and "git.pr_checks" in line["do"], line
        if state == "unknown":
            assert "by hand" not in line["do"], line
        assert fake()["calls"] and not _writes(fake()["calls"]), _writes(fake()["calls"])


def _writes(calls: list[list[str]]) -> list[list[str]]:
    """The calls among `calls` that would change something on GitHub."""
    verbs = {"PATCH", "POST", "PUT", "DELETE"}
    return [
        c for c in calls
        if {"-X", "--method", "--input"} & set(c) or verbs & set(c)
        or any(a.startswith("query=") and "mutation" in a for a in c)
        or c[:1] != ["api"] and c[:2] not in (["repo", "view"], ["auth", "token"])
    ]  # fmt: skip


@pytest.mark.parametrize("setup", [False, True])
def test_pr_check_makes_no_call_that_writes(tmp_path, fake, remote, capsys, setup) -> None:
    """782 R6: every `gh` call `pr-check`, `--setup` or not, makes is a GET or a GraphQL query,
    the tracker's `merge_requirements()` among them, on a protected branch where each of its
    reads runs."""
    root = _repo(tmp_path, READY + '[git]\nland = "pr"\npr_checks = ["check"]\n')
    fake.set(
        land={
            "rules": CHECKED,
            "branch": "protected",
            "reviews": "on",
            "status_checks": {"contexts": ["check"]},
        },
        allows={"autoMergeAllowed": False},
    )
    capsys.readouterr()
    sdlc.land_change.cmd_pr_check(root, setup=setup)
    calls = fake()["calls"]
    assert any("required_pull_request_reviews" in c[1] for c in calls if c[:1] == ["api"]), calls
    assert calls and not _writes(calls), _writes(calls)


def test_pr_check_says_what_it_couldn_t_read(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R29: a GitHub that didn't answer is `unknown`, which fails nothing by itself."""
    root = _repo(tmp_path, READY)
    monkeypatch.setenv("FAKE_GH_FAIL_PR", "settings")
    code, _, by_name = _pr_check(root, capsys)
    assert code == 0 and by_name["rebase merging"]["state"] == "unknown"
    assert by_name["gh signed in"]["state"] == "unknown" and "boom" in by_name["auto-merge"]["do"]
    left = by_name["merged branches deleted"]
    assert left["state"] == "unknown" and "boom" in left["do"], "532 R13"


# ---------------------------------------------------------------- 603: the landing question's facts

SINCE = "2026-09-28T00:00:00Z"
TEAM = [{"login": "ana"}, {"login": "bo"}, {"login": "ana"}, {"login": "dependabot[bot]"},
        {"email": "cy@example.com"}]  # fmt: skip


def _facts(home: Path, base: str = "main") -> dict:
    return _tracker(home).land_facts(base, SINCE, 15.0)


@pytest.mark.parametrize(
    "land, requires_pr, protected",
    [
        ({"branch": "protected", "rules": [{"type": "pull_request"}]}, True, True),
        ({"rules": [{"type": "deletion"}, {"type": "pull_request"}]}, True, False),
        ({"branch": "protected", "reviews": "on"}, True, True),
        ({"branch": "protected", "reviews": "off"}, False, True),
        ({"rules": [{"type": "deletion"}]}, False, False),
    ],
)
def test_land_facts_reads_each_fact(tmp_path, fake, land, requires_pr, protected) -> None:
    """603 R3: a ruleset's pull request rule, or classic protection's reviews, requires pull
    requests; distinct authors by login, else email, bots left out, from one page since `since`."""
    fake.set(land={**land, "org": True, "commits": TEAM})
    facts = _facts(tmp_path)
    assert facts == {"requires_pr": requires_pr, "protected": protected, "organisation": True,
                     "authors": 3, "capped": False, "why": {}}  # fmt: skip
    (commits,) = [c for c in fake.ran("api") if "/commits?" in c[1]]
    assert "sha=main" in commits[1] and "per_page=100" in commits[1], commits
    assert "since=2026-09-28" in commits[1].replace("%3A", ":"), commits


def _pages(fake) -> list[str]:
    """The `page` each commits read asked for, in order."""
    calls = [c[1] for c in fake.ran("api") if "/commits?" in c[1]]
    return [dict(q.split("=", 1) for q in c.partition("?")[2].split("&")).get("page", "1")
            for c in calls]  # fmt: skip


def test_land_facts_stops_once_a_team_is_seen(tmp_path, fake) -> None:
    """621: a full first page that already holds a team is read alone, and is no cap."""
    fake.set(land={"commits": [{"login": f"p{k}"} for k in range(120)]})
    facts = _facts(tmp_path)
    assert facts["authors"] == 100 and facts["capped"] is False, facts
    assert _pages(fake) == ["1"]


def test_land_facts_reads_a_second_author_on_page_two(tmp_path, fake) -> None:
    """621: one author fills the first page; the second page brings a second, and it stops."""
    fake.set(land={"commits": [{"login": "ana"}] * 100 + [{"login": "bo"}] * 100 + [{}] * 50})
    facts = _facts(tmp_path)
    assert facts["authors"] == 2 and facts["capped"] is False, facts
    assert _pages(fake) == ["1", "2"]


def test_land_facts_reads_one_author_to_the_window_s_end(tmp_path, fake) -> None:
    """621: one author over two pages, the second short, has read the whole window: 1, not
    capped, so the advice can say `local`."""
    fake.set(land={"commits": [{"login": "ana"}] * 150, "org": True})
    facts = _facts(tmp_path)
    assert facts["authors"] == 1 and facts["capped"] is False, facts
    assert _pages(fake) == ["1", "2"]
    assert sdlc.land_change.land_advice(facts)[0] == "local"


def test_land_facts_says_a_count_stopped_at_the_cap_is_capped(tmp_path, fake) -> None:
    """621: one author past the page cap: `LAND_PAGES` reads, every one full, and capped."""
    pages = sdlc._tracker_module("github").LAND_PAGES
    fake.set(land={"commits": [{"login": "ana"}] * (100 * pages + 30)})
    facts = _facts(tmp_path)
    assert facts["authors"] == 1 and facts["capped"] is True, facts
    assert _pages(fake) == [str(n) for n in range(1, pages + 1)]


def test_core_asks_the_tracker_for_a_team_s_worth() -> None:
    """621: `_land_facts()` passes `enough=LAND_TEAM`, so the tracker stops as soon as a team is
    seen."""
    asked = {}

    class Found:
        def land_facts(self, base, since, timeout, enough=0):
            asked["enough"] = enough
            return {}

    sdlc.land_change._land_facts(Found(), "main", None, "github")
    assert asked["enough"] == sdlc.land_change.LAND_TEAM


@pytest.mark.parametrize("land", [{"branch": "missing"}, {"commits": "empty"}])
def test_land_facts_on_a_new_repo_is_none_and_unprotected(tmp_path, fake, land) -> None:
    """603 R3: a base GitHub doesn't have yet, or an empty repo, is 0 authors, unprotected and
    needing no pull request; a missing branch's commits aren't read at all."""
    fake.set(land=land)
    facts = _facts(tmp_path)
    assert (facts["authors"], facts["requires_pr"], facts["protected"]) == (0, False, False), facts
    assert facts["why"] == {} and facts["organisation"] is False
    if land.get("branch") == "missing":
        assert not [c for c in fake.ran("api") if "/commits?" in c[1]]


def test_land_facts_is_unknown_where_github_can_t_say(tmp_path, fake, monkeypatch) -> None:
    """603 R3: what can't be read is null with why, never guessed: a protected branch whose
    reviews only an admin may see, with no ruleset rule; or GitHub not answering at all."""
    fake.set(land={"branch": "protected", "reviews": "denied", "org": True, "commits": TEAM})
    facts = _facts(tmp_path)
    assert facts["requires_pr"] is None and "Not Found" in facts["why"]["requires_pr"], facts
    assert facts["protected"] is True and facts["authors"] == 3 and set(facts["why"]) == {
        "requires_pr"}  # fmt: skip
    fake.set(land={"branch": "protected", "reviews": "off", "rules": "fail"})
    facts = _facts(tmp_path)
    assert facts["requires_pr"] is None and "boom" in facts["why"]["requires_pr"], facts
    monkeypatch.setenv("FAKE_GH_FAIL", "all")
    facts = _facts(tmp_path)
    fields = ("requires_pr", "protected", "organisation", "authors")
    assert [facts[f] for f in fields] == [None] * 4, facts
    assert set(facts["why"]) == set(fields) and all(facts["why"].values()), facts


WRITES = {"--method", "-X", "-f", "-F", "--field", "--raw-field", "--input"}


@pytest.mark.parametrize(
    "land",
    [{"branch": "protected", "reviews": "denied", "commits": TEAM}, {"branch": "missing"},
     {"branch": "protected", "reviews": "on"}, {"commits": "empty", "org": "fail"}],
)  # fmt: skip
def test_land_facts_only_reads(tmp_path, fake, land) -> None:
    """603 R3: every call is `gh repo view` or a `gh api` GET: no method, no field, no input."""
    fake.set(land=land)
    _facts(tmp_path)
    calls = fake()["calls"]
    assert calls and all(c[:2] == ["repo", "view"] or c[0] == "api" for c in calls), calls
    assert not [c for c in calls if WRITES & set(c)], calls
    assert not fake()["issues"] and not fake()["prs"]


U = None
# requires_pr, organisation, authors (2 a team, 1 not, None unread), and what it recommends: the
# rule `requires_pr or (organisation and a team)` in three-valued logic, row by row.
ADVICE_TABLE = [
    (True, True, 2, "pr"), (True, True, 1, "pr"), (True, True, U, "pr"),
    (True, False, 2, "pr"), (True, False, 1, "pr"), (True, False, U, "pr"),
    (True, U, 2, "pr"), (True, U, 1, "pr"), (True, U, U, "pr"),
    (False, True, 2, "pr"), (False, True, 1, "local"), (False, True, U, U),
    (False, False, 2, "local"), (False, False, 1, "local"), (False, False, U, "local"),
    (False, U, 2, U), (False, U, 1, "local"), (False, U, U, U),
    (U, True, 2, "pr"), (U, True, 1, U), (U, True, U, U),
    (U, False, 2, U), (U, False, 1, U), (U, False, U, U),
    (U, U, 2, U), (U, U, 1, U), (U, U, U, U),
]  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize("requires_pr, organisation, authors, said", ADVICE_TABLE)
def test_land_advice_truth_table(requires_pr, organisation, authors, said) -> None:
    """603 R4: a definite true is `pr`, a definite false `local`, anything undetermined None, with
    why either way; a capped count is a lower bound, so it can only make the result true."""
    facts = {"requires_pr": requires_pr, "organisation": organisation, "authors": authors,
             "capped": False, "protected": None, "why": {}}  # fmt: skip
    recommend, why = sdlc.land_change.land_advice(facts)
    assert recommend == said and why, (recommend, why)


@pytest.mark.portable
@pytest.mark.parametrize(
    "requires_pr, organisation, authors, said",
    [(False, True, 1, U), (False, U, 1, U), (False, False, 1, "local"), (True, False, 1, "pr"),
     (False, True, 2, "pr")],
)  # fmt: skip
def test_a_capped_count_only_makes_it_true(requires_pr, organisation, authors, said) -> None:
    """603 R4: a full page's count is a lower bound: below the team it is undetermined, never a
    `local`, and at the team it counts as one."""
    facts = {"requires_pr": requires_pr, "organisation": organisation, "authors": authors,
             "capped": True, "protected": None, "why": {}}  # fmt: skip
    assert sdlc.land_change.land_advice(facts)[0] == said


# ---------------------------------------------------------------- 603: pr-check for setup


def _for_setup(root: Path, capsys) -> tuple[int, dict, dict]:
    capsys.readouterr()
    code = sdlc.land_change.cmd_pr_check(root, setup=True)
    out = json.loads(capsys.readouterr().out)
    return code, out, {p["name"]: p for p in out["prerequisites"]}


def _untouched(root: Path, remote: Path, fake) -> tuple:
    return _refs(root), _refs(remote), _git(root, "status", "--porcelain", "--ignored"), fake()[
        "prs"], fake()["issues"]  # fmt: skip


def test_pr_check_for_setup_reads_the_facts_and_recommends(tmp_path, fake, remote, capsys) -> None:
    """603 R5: `--setup` adds the facts, with the base and the window, the recommendation and
    nothing assumed on a repo with its config; it changes nothing here or on the remote."""
    root = _repo(tmp_path, READY)
    fake.set(land={"branch": "protected", "rules": [{"type": "pull_request"}], "org": True,
                   "commits": TEAM})  # fmt: skip
    before = _untouched(root, remote, fake)
    code, out, _ = _for_setup(root, capsys)
    assert code == 0 and out["recommend"] == "pr" and out["assumed"] == {}, out
    facts = out["facts"]
    assert facts["base"] == "main" and facts["days"] == 90 and facts["requires_pr"] is True, facts
    assert facts["authors"] == 3 and facts["organisation"] is True and facts["why"] == {}, facts
    since = next(c[1] for c in fake.ran("api") if "/commits?" in c[1]).replace("%3A", ":")
    back = sdlc.closing.datetime.now(sdlc.closing.UTC) - sdlc.closing.timedelta(days=90)
    assert f"since={back.date().isoformat()}T00:00:00Z" in since, since
    assert _untouched(root, remote, fake) == before
    fake.set(land={"rules": "fail", "branch": "fail"})
    _, out, _ = _for_setup(root, capsys)
    assert out["recommend"] is None and out["recommend_why"], out
    capsys.readouterr()
    sdlc.land_change.cmd_pr_check(root)
    assert not {"facts", "recommend", "assumed"} & set(json.loads(capsys.readouterr().out))


@pytest.mark.parametrize("register", [False, True])
def test_pr_check_for_a_first_setup_judges_the_config_it_would_write(
    tmp_path, fake, remote, capsys, register
) -> None:
    """603 R5: with no config, the prerequisites are judged as on the GitHub tracker, and with no
    register file, on issues too, each named in `assumed`; nothing is written for either."""
    root = _repo(tmp_path, READY)
    gone = [".sdlc/config.toml"] + ([] if register else [".sdlc/work/inbox.md"])
    _git(root, "rm", "-q", *gone)
    _git(root, "commit", "-q", "-m", "Not set up")
    _git(root, "push", "-q", "origin", "main")
    before = _untouched(root, remote, fake)
    code, out, by_name = _for_setup(root, capsys)
    issues = {} if register else {"register.backend": "issues"}
    assert out["assumed"] == {"archive.target": "github", **issues}, out
    assert by_name["tracker"]["state"] == by_name["numbers"]["state"] == "met", out
    assert by_name["register"]["state"] == ("unmet" if register else "met"), out
    assert code == (1 if register else 0) and out["facts"]["base"] == "main"
    assert _untouched(root, remote, fake) == before
    assert not (root / ".sdlc" / "config.toml").exists()
    code, out, by_name = _pr_check(root, capsys)
    assert code == 1 and by_name["tracker"]["state"] == "unmet", "without --setup, as it is"


OFFER = f'and turn on "Allow auto-merge" in {REPO_NAME}\'s settings on GitHub'


def _role_reads(fake) -> list[list[str]]:
    return fake.ran("repo", "view", "--json", "viewerPermission")


@pytest.mark.parametrize(
    "allowed, role, offered",
    [(True, "ADMIN", False), (False, "ADMIN", True), (False, "MAINTAIN", False),
     (False, "fail", False)],
)  # fmt: skip
def test_pr_check_for_setup_says_what_a_pr_answer_brings(
    tmp_path, fake, remote, capsys, allowed, role, offered
) -> None:
    """782 R7: `--setup` adds `pr_defaults`, `direct` admin and what auto-merge needs: the role
    read once; the clause setup's question carries only where the setting is off and the account
    is an admin; otherwise none, and, while the setting is off, what to turn on, where, and that
    an admin can. A plain `pr-check` reads no role and has no such part."""
    root = _repo(tmp_path, READY)
    fake.set(allows={"autoMergeAllowed": allowed}, role=role)
    capsys.readouterr()
    sdlc.land_change.cmd_pr_check(root)
    assert "pr_defaults" not in json.loads(capsys.readouterr().out) and not _role_reads(fake)
    _, out, _ = _for_setup(root, capsys)
    said = out["pr_defaults"]
    assert said["direct"] == "admin" and len(_role_reads(fake)) == 1, said
    auto = said["auto_merge"]
    assert auto["allowed"] is allowed and auto["offer"] == (OFFER if offered else None), auto
    assert auto["role"] == (None if role == "fail" else role.lower()), auto
    assert auto["repo"] == REPO_NAME, auto
    if offered:
        assert REPO_NAME in auto["preview"] and "git can't undo" in auto["preview"], auto
    else:
        assert auto["preview"] is None, auto
    if allowed or offered:
        assert auto["do"] is None, auto
    else:
        assert "Allow auto-merge" in auto["do"] and "settings on GitHub" in auto["do"], auto
        assert "admin" in auto["do"], auto


def test_no_clause_is_offered_without_the_repo_s_name(tmp_path, fake, remote, capsys) -> None:
    """794 R3: off, with an admin's account, but GitHub gave no name: no clause and no preview;
    `do` says the name couldn't be read, and where a person turns the setting on."""
    root = _repo(tmp_path, READY)
    fake.set(allows={"autoMergeAllowed": False, "nameWithOwner": None}, role="ADMIN")
    auto = _for_setup(root, capsys)[1]["pr_defaults"]["auto_merge"]
    assert auto["offer"] is None and auto["preview"] is None and auto["repo"] is None, auto
    assert sdlc.AUTO_MERGE_WHERE in auto["do"] and "name couldn't be read" in auto["do"], auto


def test_a_first_setup_is_offered_auto_merge_on_the_tracker_it_assumes(
    tmp_path, fake, remote, capsys
) -> None:
    """782 R7: with no config, the GitHub tracker setup would write is assumed for the offer too;
    a repo tracked locally is offered nothing and reads no role."""
    root = _repo(tmp_path, READY)
    _git(root, "rm", "-q", ".sdlc/config.toml")
    _git(root, "commit", "-q", "-m", "Not set up")
    fake.set(allows={"autoMergeAllowed": False})
    _, out, _ = _for_setup(root, capsys)
    assert out["pr_defaults"]["auto_merge"]["offer"] == OFFER, out["pr_defaults"]
    local = _repo(tmp_path / "local", '[archive]\ntarget = "none"\n')
    before = len(_role_reads(fake))
    _, out, _ = _for_setup(local, capsys)
    auto = out["pr_defaults"]["auto_merge"]
    assert auto["offer"] is None and auto["role"] is None and auto["do"], auto
    assert len(_role_reads(fake)) == before


def _allow(root: Path, capsys, repo: str = REPO_NAME) -> tuple[int, dict]:
    capsys.readouterr()
    code = sdlc.cmd_allow_auto_merge(root, repo)
    return code, json.loads(capsys.readouterr().out)


PATCH = ["api", "-X", "PATCH", f"repos/{REPO_NAME}", "-F", "allow_auto_merge=true"]


def _patches(fake) -> list[list[str]]:
    return [c for c in fake()["calls"] if "PATCH" in c or "-X" in c or "--method" in c]


def test_allow_auto_merge_turns_the_setting_on_with_one_call(tmp_path, fake, remote, capsys):
    """782 R8: off, with an admin's account, one PATCH through the tracker, then the setting read
    back: `on` is what the re-read says."""
    root = _repo(tmp_path, READY)
    fake.set(allows={"autoMergeAllowed": False})
    code, out = _allow(root, capsys)
    assert code == 0 and out["changed"] is True and out["on"] is True, out
    assert _patches(fake) == [PATCH], _patches(fake)
    calls = [c[:2] for c in fake()["calls"]]
    assert calls[calls.index(PATCH[:2]) + 1 :].count(["api", "graphql"]) == 1, "read back"
    assert "allow-auto-merge" in sdlc.COMMANDS


def test_allow_auto_merge_already_on_writes_nothing(tmp_path, fake, remote, capsys) -> None:
    """782 R8: allowed already, exit 0, `changed` false, no write."""
    code, out = _allow(_repo(tmp_path, READY), capsys)
    assert code == 0 and out["changed"] is False and out["on"] is True, out
    assert not _patches(fake)


@pytest.mark.parametrize("case", ["local", "unread", "maintain", "refused", "ignored"])
def test_allow_auto_merge_refuses(tmp_path, fake, remote, capsys, monkeypatch, case) -> None:
    """782 R8: exit 1 off the GitHub tracker, where GitHub can't be read, or below admin, naming
    the setting and where, each with no write; with GitHub's words where it refuses the one write;
    and where the re-read still says off."""
    root = _repo(tmp_path, '[archive]\ntarget = "none"\n' if case == "local" else READY)
    fake.set(allows={"autoMergeAllowed": False}, role="MAINTAIN" if case == "maintain" else "ADMIN",
             patch=case if case in ("refused", "ignored") else None)  # fmt: skip
    if case == "unread":
        monkeypatch.setenv("FAKE_GH_FAIL", "all")
    code, out = _allow(root, capsys)
    assert code == 1 and out["why"], out
    if case in ("refused", "ignored"):
        assert _patches(fake) == [PATCH] and out["on"] is False, out
    else:
        assert not _patches(fake), _patches(fake)
    said = {"local": "github", "unread": "boom", "maintain": "Allow auto-merge",
            "refused": "Must have admin rights", "ignored": "off"}[case]  # fmt: skip
    assert said in out["why"], out
    if case == "maintain":
        assert "settings on GitHub" in out["why"] and "maintain" in out["why"], out


def test_allow_auto_merge_needs_the_repo_named(fake) -> None:
    """794 R4: without `--repo`, argparse refuses before anything runs."""
    before = len(fake()["calls"])
    with pytest.raises(SystemExit):
        sdlc._parser("", True).parse_args(["allow-auto-merge"])
    args = sdlc._parser("", True).parse_args(["allow-auto-merge", "--repo", REPO_NAME])
    assert args.repo == REPO_NAME and len(fake()["calls"]) == before


def test_allow_auto_merge_refuses_a_name_not_owner_slash_repo(tmp_path, fake, remote, capsys):
    """794 R4: a `--repo` not shaped `owner/name` is refused, exit 1 with `why`, before any call
    to GitHub."""
    root = _repo(tmp_path, READY)
    fake.set(allows={"autoMergeAllowed": False}, role="ADMIN")
    before = len(fake()["calls"])
    for repo in ("a/b/c", "../x", "x", "", "x/..", "x/y z"):
        code, out = _allow(root, capsys, repo)
        assert code == 1 and out["changed"] is False and "owner/name" in out["why"], (repo, out)
        assert len(fake()["calls"]) == before, (repo, fake()["calls"][before:])


@pytest.mark.parametrize("allowed", [False, True])
def test_allow_auto_merge_refuses_another_repo_than_the_one_named(
    tmp_path, fake, remote, capsys, allowed
) -> None:
    """794 R5: `gh` resolves another repo than the yes named: exit 1, no write, both named with
    where a person turns it on, even where that one's setting is on already."""
    root = _repo(tmp_path, READY)
    fake.set(allows={"autoMergeAllowed": allowed, "nameWithOwner": "other/fork"}, role="ADMIN")
    code, out = _allow(root, capsys)
    assert code == 1 and out["changed"] is False and not _patches(fake), out
    assert REPO_NAME in out["why"] and "other/fork" in out["why"], out
    assert sdlc.AUTO_MERGE_WHERE in out["why"], out
    code, out = _allow(root, capsys, "Other/Fork")
    assert code == 0 and out["on"] is True, "compared case-insensitively"


def test_pr_check_s_base_branch_the_remote_lacks(tmp_path, fake, capsys) -> None:
    """603 R6: a remote with no base branch yet is said so, with the push it needs first, never
    as behind or with a pull."""
    root = _repo(tmp_path, READY, remote=False)
    bare = _bare(tmp_path)
    bare.parent.mkdir(parents=True)
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
    _git(root, "remote", "add", "origin", str(bare))
    code, _, by_name = _pr_check(root, capsys)
    line = by_name["base branch"]
    assert code == 1 and line["state"] == "unmet", line
    assert "origin has no main yet" in line["do"] and "push" in line["do"], line
    assert "behind" not in line["do"] and "git pull" not in line["do"], line
