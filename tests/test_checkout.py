"""`sdlc.py checkout` (535): a change picked up on another machine from its remote branch. "The
first machine" is `test_pull_request.py`'s scratch repo, whose remote is a bare repository on disk
and whose `gh` is the suite's fake; "the second machine" is a clone of that remote."""

from __future__ import annotations

import json
import shlex
import subprocess
from pathlib import Path

import pytest
import test_pull_request as pr

sdlc, closing = pr.sdlc, pr.sdlc.closing
land_change = pr.sdlc.land_change
fake, remote = pr.fake, pr.remote  # the fixtures, whose fake `gh` reads the bare remote
_git = pr._git
LOCAL = ""  # no tracker: changes numbered by the counter, and landed here
NAME = "001-thing"
KEYS = ("commit", "commits", "base", "close", "pushed")


def _second(tmp_path: Path, name: str = "second") -> Path:
    """The second machine: a clone of the remote as it is now."""
    return pr._teammate(tmp_path, pr._bare(tmp_path), name)


def _tree(root: Path, name: str = NAME) -> Path:
    return root / ".claude" / "worktrees" / name


def _checkout(root: Path, ident: str, capsys) -> tuple[int, str, str]:
    capsys.readouterr()
    code = sdlc.cmd_checkout(root, ident)
    said = capsys.readouterr()
    return code, said.out, said.err


def _pushed(root: Path, slug: str = "thing") -> tuple[Path, str]:
    """A shipped change whose branch was pushed by hand, never proposed."""
    tree, branch = pr._shipped(root, slug)
    _git(root, "push", "-q", "origin", branch)
    return tree, branch


def _kept(root: Path) -> tuple:
    """What a refusal leaves as it was: every ref but the remote-tracking ones, the proposal record,
    the worktree list and the main checkout's files."""
    refs = [r for r in pr._refs(root).splitlines() if not r.startswith("refs/remotes/")]
    files = {
        p.relative_to(root).as_posix(): p.read_bytes()
        for p in root.rglob("*") if p.is_file() and ".git" not in p.relative_to(root).parts[:1]
    }  # fmt: skip
    return refs, pr._record(root), _git(root, "worktree", "list", "--porcelain"), files


# ---------------------------------------------------------------- making the worktree


def test_a_pushed_branch_gets_its_worktree(tmp_path, capsys) -> None:
    """R1, R3: the worktree is at `.claude/worktrees/NNN-slug` on a branch of that name at the
    remote's tip, with no upstream; the main checkout is clean and the remote never moved."""
    _pushed(pr._repo(tmp_path, LOCAL))
    second, bare = _second(tmp_path), pr._bare(tmp_path)
    before = pr._refs(bare)
    code, out, err = _checkout(second, "1", capsys)
    assert code == 0, err
    tree = _tree(second)
    assert (tree / ".sdlc" / "work" / NAME / "intent.md").is_file()
    assert _git(tree, "branch", "--show-current") == NAME
    assert _git(second, "rev-parse", NAME) == _git(bare, "rev-parse", NAME)
    assert tree.as_posix() in out and "/sdlc:close 001" in out
    assert _git(second, "status", "--porcelain") == "" == _git(tree, "status", "--porcelain")
    assert pr._refs(bare) == before
    upstream = subprocess.run(
        ["git", "-C", str(second), "config", f"branch.{NAME}.merge"], capture_output=True, text=True
    )
    assert upstream.stdout == ""


def test_a_proposed_change_is_checked_out_before_its_close(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R2, R3: the remote's tip is the `Close` commit, which holds no folder; the branch is at the
    commit before it, where the first machine's is."""
    root = pr._repo(tmp_path)
    pr._proposed(root, capsys, monkeypatch)
    second = _second(tmp_path)
    code, _, err = _checkout(second, "001", capsys)
    assert code == 0, err
    assert _git(second, "rev-parse", NAME) == _git(remote, "rev-parse", f"{NAME}~1")
    assert _git(second, "rev-parse", NAME) == _git(root, "rev-parse", NAME)
    assert (_tree(second) / ".sdlc" / "work" / NAME / "intent.md").is_file()
    assert _git(_tree(second), "status", "--porcelain") == ""
    assert not _git(second, "config", "--get-regexp", "^branch\\..*\\.remote$").count(NAME)


def test_a_local_branch_at_the_commit_is_used_as_it_is(tmp_path, capsys) -> None:
    """R4: a branch already there, with no worktree, gets one and isn't moved."""
    _pushed(pr._repo(tmp_path, LOCAL))
    second = _second(tmp_path)
    _git(second, "branch", "--no-track", NAME, f"origin/{NAME}")
    before = _git(second, "rev-parse", NAME)
    code, _, err = _checkout(second, "001", capsys)
    assert code == 0, err
    assert _git(second, "rev-parse", NAME) == before
    assert _git(_tree(second), "branch", "--show-current") == NAME


@pytest.mark.parametrize(
    "ident, held, found",
    [
        ("12", ["012-slug", "120-slug"], ["012-slug"]),
        ("012", ["012-slug", "120-slug"], ["012-slug"]),
        ("012-slug", ["012-slug", "120-slug"], ["012-slug"]),
        ("120", ["012-slug"], []),
        ("1203", ["1203-slug", "120-slug", "012-slug"], ["1203-slug"]),
        ("12", ["1203-slug", "2024-cleanup", "main"], []),
    ],
)
def test_the_change_is_named_as_everywhere(tmp_path, monkeypatch, ident, held, found) -> None:
    """R5: the number is matched by value, never as a prefix, among the remote's branches."""
    listed = "".join(f"{'a' * 40}\trefs/heads/{name}\n" for name in held)
    done = subprocess.CompletedProcess([], 0, listed, "")
    monkeypatch.setattr(closing, "_ask_remote", lambda *a: done)
    names, why = sdlc._remote_branches(tmp_path, "origin", ident)
    assert (names, why) == (found, None)


# ---------------------------------------------------------------- what it refuses


def _no_base(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
    _git(second, "branch", "-m", "main", "trunk")
    _git(second, "remote", "set-head", "origin", "-d")
    return "001", ["no base branch"]


def _no_remote(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
    _git(second, "remote", "remove", "origin")
    return "001", ["no remote 'origin'", "release.remote"]


def _unreadable(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
    _git(second, "remote", "set-url", "origin", str(tmp_path / "gone.git"))
    return "001", ["couldn't read origin", "does not appear to be a git repository"]


def _no_branch(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
    return "002", ["origin has no branch for change 002"]


def _two_branches(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
    _git(root, "push", "-q", "origin", f"{NAME}:refs/heads/001-other")
    return "001", ["001-other", NAME, "2 branches"]


def _no_folder(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
    _git(root, "push", "-q", "origin", "main:refs/heads/002-empty")
    return "002", ["no .sdlc/work/002-empty/intent.md"]


def _relabelled(root: Path, old: str, new: str) -> None:
    """The change's intent edited in a commit pushed to its branch."""
    path = _tree(root) / ".sdlc" / "work" / NAME / "intent.md"
    path.write_text(path.read_text(encoding="utf-8").replace(old, new, 1), encoding="utf-8")
    _git(_tree(root), "commit", "-q", "-am", "relabelled")
    _git(root, "push", "-q", "origin", NAME)


def _other_id(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
    _relabelled(root, "id: 001", "id: 007")
    return "001", ["id: 007"]


def _other_slug(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
    _relabelled(root, "slug: thing", "slug: other")
    return "001", ["slug: other"]


def _have_it(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
    assert _checkout(second, "001", capsys)[0] == 0
    return "001", ["already checked out", _tree(second).as_posix()]


def _mid_rebase(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
    assert _checkout(second, "001", capsys)[0] == 0
    (second / "thing.txt").write_text("another\n", encoding="utf-8")
    _git(second, "add", "-A")
    _git(second, "commit", "-q", "-m", "clash")
    done = subprocess.run(["git", "-C", str(_tree(second)), "rebase", "main"], capture_output=True)
    assert done.returncode and sdlc._rebasing(_tree(second))
    return "001", ["already checked out", _tree(second).as_posix()]


def _in_the_way(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
    _tree(second).mkdir(parents=True)
    (_tree(second) / "notes.txt").write_text("mine\n", encoding="utf-8")
    return "001", [_tree(second).as_posix(), "isn't a checkout"]


def _number_taken(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
    # A folder in the main checkout: `new` without a worktree, never committed.
    folder = second / ".sdlc" / "work" / "001-mine"
    folder.mkdir()
    (folder / "intent.md").write_text("mine\n", encoding="utf-8")
    return "001-thing", ["001-mine", "holds the number"]


def _branch_moved(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
    _git(second, "branch", "--no-track", NAME, "main")
    return "001", [_git(second, "rev-parse", "main")[:10], _git(root, "rev-parse", NAME)[:10]]


REFUSALS = [
    _no_base, _no_remote, _unreadable, _no_branch, _two_branches, _no_folder, _other_id,
    _other_slug, _have_it, _mid_rebase, _in_the_way, _number_taken, _branch_moved,
]  # fmt: skip


@pytest.mark.parametrize("case", REFUSALS, ids=lambda c: c.__name__.strip("_"))
def test_it_refuses_and_changes_nothing(tmp_path, capsys, monkeypatch, case) -> None:
    """R6: exit 1 and a `⚠` line naming the cause; the branches, the record, the worktrees and the
    main checkout's files are as they were."""
    root = pr._repo(tmp_path, LOCAL)
    _pushed(root)
    second = _second(tmp_path)
    ident, words = case(tmp_path, root, second, capsys, monkeypatch)
    sdlc._TRUNKS.clear()  # detected once a process, and this case may just have renamed it
    before = _kept(second)
    code, _, err = _checkout(second, ident, capsys)
    assert code == 1 and err.startswith("⚠"), err
    assert not [w for w in words if w not in err], err
    assert _kept(second) == before


def test_a_local_branch_at_the_close_commit_says_how_to_go_on(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R6: `git checkout NNN-slug` leaves the branch at the `Close`: refused, saying the remote
    holds all of it, so deleting the branch loses nothing."""
    pr._proposed(pr._repo(tmp_path), capsys, monkeypatch)
    second = _second(tmp_path)
    _git(second, "branch", "--no-track", NAME, f"origin/{NAME}")
    before = _kept(second)
    code, _, err = _checkout(second, "001", capsys)
    assert code == 1 and f"git branch -d {NAME}" in err and "origin holds" in err, err
    assert _kept(second) == before


def _remade(bare: Path, tree_of: str, *parents: str, body: str) -> None:
    """The branch's tip on the remote made again with `parents` and `body`."""
    args = [a for p in parents for a in ("-p", p)]
    sha = _git(bare, "commit-tree", f"{tree_of}^{{tree}}", *args, "-m", f"Close {NAME}", "-m", body)
    _git(bare, "update-ref", f"refs/heads/{NAME}", sha)


@pytest.mark.parametrize(
    "part, said",
    [
        ("two parents", "2 parents"),
        ("no trailers", "Sdlc-LandedVia"),
        ("way", "Sdlc-LandedVia"),
        ("way direct", "Sdlc-LandedVia"),
        ("count unread", "Sdlc-LandedVia"),
        ("no base", "Sdlc-Base"),
        ("base elsewhere", "Sdlc-Base"),
        ("base by name", "Sdlc-Base"),
        ("base beside it", "isn't under it"),
        ("count", "2 commit(s)"),
    ],
)
def test_a_close_that_isn_t_a_proposal_is_refused(
    tmp_path, fake, remote, capsys, monkeypatch, part, said
) -> None:
    """R7: a tip named `Close NNN-slug` is taken as a proposal only when its parent, its trailers
    and the commits between its base and its parent all agree; the refusal says which doesn't."""
    pr._proposed(pr._repo(tmp_path), capsys, monkeypatch)
    tip = _git(remote, "rev-parse", NAME)
    # A commit beside the change: as many lie between the two as its trailer counts.
    beside = pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"x.txt": "x\n"}, "Theirs")
    _git(remote, "update-ref", "refs/heads/topic", beside)
    _git(remote, "update-ref", "refs/heads/main", f"{beside}~1")
    main, via = _git(remote, "rev-parse", "main"), "Sdlc-LandedVia: way=pr commits=1"
    parents, body = [f"{tip}^"], f"Sdlc-Base: {main}\n{via}"
    if part == "two parents":
        parents.append(main)
    body = {
        "no trailers": "Nothing.",
        "way": body.replace("way=pr", "way=local"),
        # 682 R17: a direct landing's `Close` is never one to adopt.
        "way direct": body.replace("way=pr commits=1", "way=direct"),
        "count unread": body.replace("commits=1", "commits=one"),
        "no base": via,
        "base elsewhere": body.replace(main, "0" * 40),
        "base by name": body.replace(main, "main"),
        "base beside it": body.replace(main, beside),
        "count": body.replace("commits=1", "commits=2"),
    }.get(part, body)
    _remade(remote, tip, *parents, body=body)
    second = _second(tmp_path)
    before = _kept(second)
    code, _, err = _checkout(second, "001", capsys)
    assert code == 1 and f"Close {NAME}" in err and said in err, err
    assert _kept(second) == before
    # The same commit with nothing wrong is taken.
    _remade(remote, tip, f"{tip}^", body=f"Sdlc-Base: {main}\n{via}")
    assert _checkout(second, "001", capsys)[0] == 0


# ---------------------------------------------------------------- numbering


@pytest.mark.parametrize("last", ["000", "009"])
def test_it_claims_no_number(tmp_path, capsys, last) -> None:
    """R18: the main checkout's counter is byte for byte as it was, below the change's number or
    above it, and `next` is never lower than it would have been."""
    _pushed(pr._repo(tmp_path, LOCAL))
    second = _second(tmp_path)
    counter = second / ".sdlc" / "last-id"
    counter.write_text(f"{last}\n", encoding="utf-8")
    _git(second, "add", "-A")
    _git(second, "commit", "-q", "-m", "a counter of its own")
    held, before = counter.read_bytes(), int(sdlc.next_id(second))
    assert before == int(last) + 1
    assert _checkout(second, "001", capsys)[0] == 0
    assert counter.read_bytes() == held
    assert int(sdlc.next_id(second)) == max(before, 2)


def test_it_opens_no_issue(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R18: numbered by GitHub, a checkout reads the pull request and opens nothing."""
    pr._proposed(pr._repo(tmp_path), capsys, monkeypatch)
    before = fake()["issues"], len(fake.ran("issue"))
    second = _second(tmp_path)
    assert _checkout(second, "001", capsys)[0] == 0
    assert (fake()["issues"], len(fake.ran("issue"))) == before
    assert not (_tree(second) / ".sdlc" / "last-id").exists(), "GitHub's numbers need no counter"


@pytest.mark.parametrize("counter, left", [(None, "003"), ("001", "003"), ("007", "007")])
def test_the_worktree_s_own_counter(tmp_path, capsys, counter, left) -> None:
    """R19: the branch's own counter is kept, and raised to the change's number only when it is
    missing or lower, for ship to commit; once such a change closes, its number isn't handed out
    again."""
    root = pr._repo(tmp_path, LOCAL)
    (root / ".sdlc" / "last-id").write_text("002\n", encoding="utf-8")
    _git(root, "commit", "-q", "--allow-empty", "-m", "before")
    tree, branch = pr._shipped(root)
    assert branch == "003-thing"
    path = tree / ".sdlc" / "last-id"
    path.unlink() if counter is None else path.write_text(f"{counter}\n", encoding="utf-8")
    _git(tree, "add", "-A")
    if _git(tree, "status", "--porcelain"):
        _git(tree, "commit", "-q", "-m", "counter")
    _git(root, "push", "-q", "origin", branch)
    second = _second(tmp_path)
    assert _checkout(second, "003", capsys)[0] == 0
    made = _tree(second, branch)
    assert (made / ".sdlc" / "last-id").read_text(encoding="utf-8").strip() == left
    assert bool(_git(made, "status", "--porcelain")) == (counter != left)


@pytest.mark.parametrize("link", ["last-id.tmp", "last-id"])
def test_a_link_the_branch_holds_is_never_written_through(tmp_path, capsys, link) -> None:
    """R19: the branch's files are whoever pushed it's, so a symlink where the counter is written
    leaves what it names alone, and the counter is a file of its own."""
    root, outside = pr._repo(tmp_path, LOCAL), tmp_path / "outside.txt"
    outside.write_text("precious\n", encoding="utf-8")
    tree, branch = pr._shipped(root)
    (tree / ".sdlc" / "last-id").unlink()
    (tree / ".sdlc" / link).symlink_to(outside)
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "a link")
    _git(root, "push", "-q", "origin", branch)
    second = _second(tmp_path)
    assert _checkout(second, "001", capsys)[0] == 0
    assert outside.read_text(encoding="utf-8") == "precious\n"
    counter = _tree(second) / ".sdlc" / "last-id"
    assert counter.read_text(encoding="utf-8") == "001\n" and not counter.is_symlink()


def test_a_change_pushed_before_its_counter_keeps_its_number(tmp_path, capsys, monkeypatch) -> None:
    """R19: closed from the second machine, the number it held isn't given to the next change."""
    root = pr._repo(tmp_path, LOCAL)
    tree, branch = pr._shipped(root)
    _git(tree, "rm", "-q", "--cached", ".sdlc/last-id")
    _git(tree, "commit", "-q", "-m", "no counter")
    _git(root, "push", "-q", "origin", branch)
    second = _second(tmp_path)
    (second / ".sdlc" / "last-id").write_text("000\n", encoding="utf-8")
    _git(second, "add", "-A")
    _git(second, "commit", "-q", "-m", "a counter of its own")
    assert _checkout(second, "001", capsys)[0] == 0
    made = _tree(second)
    _git(made, "add", "-A")
    _git(made, "commit", "-q", "-m", "ship")
    subprocess.run(["git", "-C", str(made), "rebase", "-q", "-X", "theirs", "main"], check=True)
    code, out = pr._close(second, "001", capsys, monkeypatch)
    assert code == 0, out
    assert sdlc.next_id(second) == "002"


def test_a_shipped_change_s_worktree_is_clean(tmp_path, capsys) -> None:
    """R19: one shipped with its counter is left as it was committed, so close takes it."""
    _pushed(pr._repo(tmp_path, LOCAL))
    second = _second(tmp_path)
    assert _checkout(second, "001", capsys)[0] == 0
    assert _git(_tree(second), "status", "--porcelain") == ""
    assert (_tree(second) / ".sdlc" / "last-id").read_text(encoding="utf-8") == "001\n"


# ---------------------------------------------------------------- the proposal, so close can go on


def _elsewhere(tmp_path: Path, capsys, monkeypatch, config: str = pr.PR) -> tuple[Path, Path]:
    """The first machine, its change proposed, and a second one that hasn't checked it out."""
    root = pr._repo(tmp_path, config)
    pr._proposed(root, capsys, monkeypatch)
    return root, _second(tmp_path)


def _picked_up(tmp_path: Path, capsys, monkeypatch, **more) -> tuple[Path, Path]:
    """The two machines, once the second has checked the proposed change out."""
    root, second = _elsewhere(tmp_path, capsys, monkeypatch, **more)
    code, _, err = _checkout(second, "001", capsys)
    assert code == 0, err
    return root, second


def test_the_record_is_the_first_machine_s(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R8, R9, R10: the entry holds what the first machine's does of the proposal, with the pull
    request's link and the text it shows, and never its number or what a yes there approved."""
    root, second = _picked_up(tmp_path, capsys, monkeypatch)
    theirs, ours = pr._record(root)[NAME], pr._record(second)[NAME]
    assert {k: ours[k] for k in KEYS} == {k: theirs[k] for k in KEYS}
    assert ours["url"] == theirs["url"] and ours.get("told") == ours["commit"]
    assert "approved" in theirs and not {"number", "approved"} & set(ours)
    assert _git(second, "rev-parse", f"refs/sdlc/proposed/{NAME}") == ours["close"]


def test_the_first_close_here_asks_whatever_was_answered_there(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R9: the yes stays on the machine it was given on; one given here covers the later runs."""
    root, second = _picked_up(tmp_path, capsys, monkeypatch)
    assert pr._close(root, "001", capsys, monkeypatch, check_only=True)[1]["asks"] is False
    code, out = pr._close(second, "001", capsys, monkeypatch, check_only=True)
    assert code == 0 and out["asks"] is True and f"#{out['pr']['number']}" in out["question"], out
    assert pr._yes(second, "001", capsys, monkeypatch)[0] == 0
    assert pr._close(second, "001", capsys, monkeypatch, check_only=True)[1]["asks"] is False


def _edited(fake) -> str:
    """The pull request's text, edited on GitHub since it was proposed."""
    fake.pr(fake()["prs"][0]["number"], body="Edited by a reviewer.\n")
    return "Edited by a reviewer.\n"


def test_a_close_that_waits_leaves_the_text_alone(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R10, R13: it waits on the one pull request open, and pushes nothing."""
    _, second = _picked_up(tmp_path, capsys, monkeypatch)
    text, before = _edited(fake), pr._refs(remote)
    code, out = pr._yes(second, "001", capsys, monkeypatch)
    assert code == 0 and out["state"] == "proposed" and out["refusals"] == [], out
    (one,) = fake()["prs"]
    assert one["body"] == text and pr._refs(remote) == before


def test_a_close_after_the_base_moved_refreshes_it(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R10, R13: rebased, made again and pushed to the same pull request, its text left alone."""
    _, second = _picked_up(tmp_path, capsys, monkeypatch)
    text = _edited(fake)
    pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")
    code, out = pr._yes(second, "001", capsys, monkeypatch)
    assert code == 0 and out["state"] == "proposed", out
    assert pr._line(remote, NAME) == [f"Close {NAME}", f"ship {NAME}", "Theirs", "init"]
    (one,) = fake()["prs"]
    assert one["body"] == text
    assert pr._record(second)[NAME]["pushed"] == _git(remote, "rev-parse", NAME)


def test_a_close_after_the_merge_finishes(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R13, R3: merged by rebase, which gives every commit a new sha: the base branch here is the
    remote's, the issue is archived, and the worktree, the branch and the record are gone."""
    _, second = _picked_up(tmp_path, capsys, monkeypatch)
    pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")
    sha = pr._merge(tmp_path, remote, fake, NAME)
    code, out = pr._yes(second, "001", capsys, monkeypatch)
    assert code == 0 and out["state"] == "merged", out
    assert out["done"][-2:] == ["remove worktree", "delete branch"]
    assert _git(second, "rev-parse", "main") == sha and "archive" in out["done"]
    assert not _tree(second).exists() and _git(second, "branch", "--list", NAME) == ""
    assert pr._record(second) == {} and "refs/sdlc/" not in pr._refs(second)


@pytest.mark.parametrize("why", ["view fails", "another head", "none open"])
def test_a_pull_request_that_isn_t_read_is_said(
    tmp_path, fake, remote, capsys, monkeypatch, why
) -> None:
    """R10: one GitHub won't show, or whose head isn't the `Close`, gives no link and no `told`,
    and the output says so; the record still holds the rest."""
    _, second = _elsewhere(tmp_path, capsys, monkeypatch)
    with monkeypatch.context() as m:
        if why == "view fails":
            m.setenv("FAKE_GH_FAIL_PR", "view")
        elif why == "another head":
            fake.pr(fake()["prs"][0]["number"], state="CLOSED", headRefOid="b" * 40)
        else:
            fake.set(prs=[])
        code, out, _ = _checkout(second, "001", capsys)
    assert code == 0 and "pull request" in out and "⚠" in out, out
    assert set(pr._record(second)[NAME]) == set(KEYS)


@pytest.mark.parametrize("how", ["close", "check"])
def test_a_close_that_can_t_read_it_changes_nothing(
    tmp_path, fake, remote, capsys, monkeypatch, how
) -> None:
    """R11: the entry has the link and no number: GitHub unreadable is a refusal, never a second
    pull request."""
    _, second = _picked_up(tmp_path, capsys, monkeypatch)
    before = _kept(second), pr._refs(remote), fake()["prs"]
    monkeypatch.setenv("FAKE_GH_FAIL_PR", "view")
    code, out = pr._close(second, "001", capsys, monkeypatch, check_only=how == "check")
    assert code == 1 and "couldn't read" in out["refusals"][0] and "boom" in out["refusals"][0], out
    assert (_kept(second), pr._refs(remote), fake()["prs"]) == before


def _pushed_to_since(tmp_path: Path, remote, capsys, monkeypatch, linked: bool) -> Path:
    """The second machine, the proposed change checked out there with its pull request's link or,
    GitHub unreadable then, without, and a teammate's commit pushed to its branch since."""
    _, second = _elsewhere(tmp_path, capsys, monkeypatch)
    with monkeypatch.context() as m:
        if not linked:
            m.setenv("FAKE_GH_FAIL_PR", "view")
        assert _checkout(second, "001", capsys)[0] == 0
    assert ("url" in pr._record(second)[NAME]) == linked
    pr._push_theirs(pr._teammate(tmp_path, remote), NAME, {"fix.txt": "x\n"}, "Fix a typo")
    return second


@pytest.mark.parametrize("linked", [True, False])
def test_a_pull_request_a_teammate_pushed_to_is_still_the_change_s(
    tmp_path, fake, remote, capsys, monkeypatch, linked
) -> None:
    """R13: its head is no longer the `Close` checked out, and close reads it all the same, by the
    link or as the one open from the branch, so their commit is one on this pull request; the record
    is left as it was."""
    second = _pushed_to_since(tmp_path, remote, capsys, monkeypatch, linked)
    before = _kept(second)
    out = pr._close(second, "001", capsys, monkeypatch, check_only=True)[1]
    assert out.get("pr", {}).get("number") == fake()["prs"][0]["number"], out
    assert _kept(second) == before


@pytest.mark.skipif(not hasattr(land_change, "_sort_fixups"), reason="needs 533, which folds them")
@pytest.mark.parametrize("linked", [True, False])
def test_a_teammate_s_commit_is_folded_from_here_too(
    tmp_path, fake, remote, capsys, monkeypatch, linked
) -> None:
    """R13, with 533: the first close here asks to fold a commit pushed since the checkout, never
    names a push that would take it off, and folds it on a yes."""
    second = _pushed_to_since(tmp_path, remote, capsys, monkeypatch, linked)
    code, out = pr._close(second, "001", capsys, monkeypatch, check_only=True)
    assert code == 0 and out["asks"] is True and "Fix a typo" in out["question"], out
    assert [f["subject"] for f in out["fold"]["commits"]] == ["Fix a typo"]
    assert "--force-with-lease" not in json.dumps(out)
    code, out = pr._yes(second, "001", capsys, monkeypatch)
    assert code == 0 and out["state"] == "proposed", out
    assert pr._line(remote, NAME) == [f"Close {NAME}", f"ship {NAME}", "init"]
    assert _git(remote, "show", f"{NAME}^:fix.txt") == "x" and len(fake()["prs"]) == 1


def test_a_dropped_change_s_close_that_can_t_read_it_refuses(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R11: a drop never goes on over a pull request that may have merged: neither `drop` nor the
    close of one dropped while it could be read."""
    _, second = _picked_up(tmp_path, capsys, monkeypatch)
    with monkeypatch.context() as m:
        m.setenv("FAKE_GH_FAIL_PR", "view")
        assert "couldn't be read" in (sdlc._undroppable(second, NAME) or "")
    assert pr._dropped(second, _tree(second), NAME, capsys)[0] == 0
    before = _kept(second), pr._refs(remote), fake()["prs"]
    monkeypatch.setenv("FAKE_GH_FAIL_PR", "view")
    code, out = pr._close(second, "001", capsys, monkeypatch)
    assert code == 1 and "can't be withdrawn" in out["refusals"][0], out
    assert (_kept(second), pr._refs(remote), fake()["prs"]) == before


def test_a_change_refreshed_there_then_merged_isn_t_dropped_here(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R11: the pull request's head is no longer the commit recorded here, and it merged all the
    same: a drop says so, and never marks a landed change as dropped."""
    root, second = _picked_up(tmp_path, capsys, monkeypatch)
    assert sdlc._undroppable(second, NAME) is None, "open, it can still be given up"
    pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")
    assert pr._yes(root, "001", capsys, monkeypatch)[0] == 0
    assert pr._record(second)[NAME]["pushed"] != _git(remote, "rev-parse", NAME)
    pr._merge(tmp_path, remote, fake, NAME)
    code, out = pr._dropped(second, _tree(second), NAME, capsys)
    assert code == 1 and "merged" in out["refusals"][0], out


def test_a_drop_made_here_before_it_merged_isn_t_recorded(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R11: dropped here while the pull request was open, then refreshed and merged from the first
    machine: its head isn't the commit recorded here, and the link alone says it is this one. Close
    refuses, since the change landed, and records no drop."""
    root, second = _picked_up(tmp_path, capsys, monkeypatch)
    assert pr._dropped(second, _tree(second), NAME, capsys)[0] == 0
    pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")
    assert pr._yes(root, "001", capsys, monkeypatch)[0] == 0
    pr._merge(tmp_path, remote, fake, NAME)
    assert pr._record(second)[NAME]["pushed"] != fake()["prs"][0]["headRefOid"]
    before = _kept(second), pr._refs(remote), fake()["prs"], fake()["issues"]
    code, out = pr._close(second, "001", capsys, monkeypatch)
    assert code == 1 and "landed and isn't a drop" in out["refusals"][0], out
    assert (_kept(second), pr._refs(remote), fake()["prs"], fake()["issues"]) == before
    assert f"Drop {NAME}" not in _git(second, "log", "--all", "--format=%s")


@pytest.mark.portable
def test_status_says_a_pull_request_was_opened_elsewhere() -> None:
    """R12: an entry a checkout wrote says close goes on with it, with its link; one with neither a
    link nor a number says what it did."""
    entry = dict.fromkeys(KEYS, "a")
    said = sdlc.proposal_said("012-slug", {**entry, "url": "https://x/pull/3"})
    assert said == {
        "said": "its pull request was opened from another checkout: /sdlc:close 012 goes on "
                "with it",
        "url": "https://x/pull/3",
    }  # fmt: skip
    assert sdlc.proposal_said("012-slug", entry) == {
        "said": "its pull request isn't open yet: /sdlc:close 012", "url": None,
    }  # fmt: skip


@pytest.mark.parametrize("same", [True, False])
def test_an_entry_already_here(tmp_path, fake, remote, capsys, monkeypatch, same) -> None:
    """R14: kept whole when what it pushed is the remote's tip, and replaced by what the tip says
    otherwise."""
    root, second = _elsewhere(tmp_path, capsys, monkeypatch)
    tip = _git(remote, "rev-parse", NAME)
    old = {"commit": "a", "commits": 9, "base": "b", "close": "c", "number": 7,
           "pushed": tip if same else "c"}  # fmt: skip
    (second / ".git" / "sdlc-proposals.json").write_text(
        json.dumps({NAME: old, "009-other": {"close": "d"}}), encoding="utf-8"
    )
    assert _checkout(second, "001", capsys)[0] == 0
    record = pr._record(second)
    assert record["009-other"] == {"close": "d"}
    if same:
        assert record[NAME] == old
    else:
        assert {k: record[NAME][k] for k in KEYS} == {k: pr._record(root)[NAME][k] for k in KEYS}
        assert "number" not in record[NAME]


@pytest.mark.parametrize("held", [False, True])
def test_a_worktree_that_can_t_be_made_takes_the_record_back(
    tmp_path, fake, remote, capsys, monkeypatch, held
) -> None:
    """R15: a failed `git worktree add` leaves the record and the ref as they were, an older entry
    put back; the next run goes through."""
    _, second = _elsewhere(tmp_path, capsys, monkeypatch)
    if held:
        (second / ".git" / "sdlc-proposals.json").write_text(
            json.dumps({NAME: {"pushed": "c"}}), encoding="utf-8"
        )
        _git(second, "update-ref", f"refs/sdlc/proposed/{NAME}", "main")
    before = _kept(second)
    with monkeypatch.context() as m:
        m.setattr(sdlc, "_add_worktree", lambda *a: (None, "disk full"))
        code, _, err = _checkout(second, "001", capsys)
    assert code == 1 and "disk full" in err, err
    assert _kept(second) == before
    assert _checkout(second, "001", capsys)[0] == 0


def test_a_run_killed_before_its_worktree_is_run_again(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R15: the record is written before the worktree, so a run killed between the two leaves one
    the next run takes as it is."""
    root, second = _elsewhere(tmp_path, capsys, monkeypatch)

    def killed(*args):
        raise pr.Stopped

    with monkeypatch.context() as m:
        m.setattr(sdlc, "_add_worktree", killed)
        with pytest.raises(pr.Stopped):
            _checkout(second, "001", capsys)
    assert pr._record(second)[NAME]["pushed"] == _git(remote, "rev-parse", NAME)
    assert _checkout(second, "001", capsys)[0] == 0
    code, out = pr._yes(second, "001", capsys, monkeypatch)
    assert code == 0 and out["state"] == "proposed" and len(fake()["prs"]) == 1, out


def test_a_worktree_made_though_git_failed_is_kept_with_its_record(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R15: a host's `post-checkout` hook that fails has `git worktree add` fail once the worktree
    stands: it is the change's checkout, so the record stays with it and the failure is said."""
    _, second = _elsewhere(tmp_path, capsys, monkeypatch)
    hook = second / ".git" / "hooks" / "post-checkout"
    hook.write_text("#!/bin/sh\necho no tools >&2\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)
    code, out, err = _checkout(second, "001", capsys)
    assert code == 0 and "no tools" in out, (out, err)
    assert _tree(second).exists() and NAME in pr._record(second)


# ---------------------------------------------------------------- setup


def _with_setup(command: str) -> str:
    return f"[commands]\nworktree_setup = {json.dumps(command)}\n"


def test_the_base_branch_s_setup_runs_once_after_the_worktree(tmp_path, capsys) -> None:
    """R16: from the main checkout, with both paths filled, the worktree there already; the command
    the change's own branch sets never runs."""
    log = (tmp_path / "ran.txt").as_posix()
    said = f'echo "$(pwd -P) {{worktree}} {{main}} $(ls {{worktree}}/thing.txt)" >> {log}'
    root = pr._repo(tmp_path, _with_setup(said))
    tree, _ = pr._shipped(root)
    (tree / ".sdlc" / "config.toml").write_text(_with_setup(f"echo theirs >> {log}"), "utf-8")
    _git(tree, "commit", "-q", "-am", "another setup")
    _git(root, "push", "-q", "origin", NAME)
    second = _second(tmp_path)
    code, out, _ = _checkout(second, "001", capsys)
    made = _tree(second).as_posix()
    assert code == 0 and "worktree_setup" in out and "⚠" not in out, out
    assert Path(log).read_text(encoding="utf-8").splitlines() == [
        f"{second.resolve().as_posix()} {made} {second.as_posix()} {made}/thing.txt"
    ]


def test_no_setup_configured_is_said(tmp_path, capsys) -> None:
    """R16: unset, nothing runs and the output says so."""
    _pushed(pr._repo(tmp_path, LOCAL))
    code, out, _ = _checkout(_second(tmp_path), "001", capsys)
    assert code == 0 and "no commands.worktree_setup" in out, out


@pytest.mark.parametrize("how", ["fails", "times out", "can't start"])
def test_a_setup_that_goes_wrong_leaves_the_worktree(tmp_path, capsys, monkeypatch, how) -> None:
    """R17: exit 0, the worktree in place, and one `⚠` line with the command, how it ended and the
    end of what it said."""
    command = "echo no network >&2; exit 3"
    if how == "times out":
        command = "echo still-going; sleep 30"
    _pushed(pr._repo(tmp_path, _with_setup(command)))
    second = _second(tmp_path)
    if how == "times out":
        monkeypatch.setattr(sdlc, "SETUP_TIMEOUT", 2)
    if how == "can't start":
        monkeypatch.setattr(sdlc, "_sh", lambda c: [str(tmp_path / "no-sh"), c])
    code, out, _ = _checkout(second, "001", capsys)
    assert code == 0 and _tree(second).is_dir()
    warned = [ln for ln in out.splitlines() if "⚠" in ln]
    ended = {"fails": ["exit 3", "no network"], "times out": ["timed out after 2s: still-going"],
             "can't start": ["couldn't run", "no-sh"]}[how]  # fmt: skip
    assert len(warned) == 1 and not [w for w in (command, *ended) if w not in warned[0]], out


def test_setup_runs_with_the_lock_let_go(tmp_path, capsys, monkeypatch) -> None:
    """R16: a setup can take minutes, which no other session's close waits out."""
    _pushed(pr._repo(tmp_path, _with_setup("true")))
    second, depths = _second(tmp_path), []
    run = sdlc._run_worktree_setup

    def seen(*args):
        depths.append(sum(closing._lock_depth().values()))
        return run(*args)

    monkeypatch.setattr(sdlc, "_run_worktree_setup", seen)
    assert _checkout(second, "001", capsys)[0] == 0
    assert depths == [0]


# ---------------------------------------------------------------- what it warns of


def test_a_branch_pushed_by_hand_is_warned_of_in_pr_mode(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """The spec's limits: with `land = "pr"`, close refuses a branch it never proposed, so the
    output says so where the worktree is made."""
    _pushed(pr._repo(tmp_path))
    second = _second(tmp_path)
    code, out, _ = _checkout(second, "001", capsys)
    assert code == 0 and "never proposed" in out, out
    code, said = pr._close(second, "001", capsys, monkeypatch)
    assert code == 1 and "close didn't push" in said["refusals"][0], said
    # The next step printed isn't the close it warns of, and once followed, close goes on.
    step = out.partition("next: ")[2].strip()
    assert step.startswith("take ") and step.endswith("then /sdlc:close 001"), out
    subprocess.run(shlex.split(step.split("`")[1]), cwd=second, check=True, capture_output=True)
    code, said = pr._yes(second, "001", capsys, monkeypatch)
    assert code == 0 and said["state"] == "proposed", said


def test_a_change_the_base_already_closed_is_warned_of(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """The spec's limits: nothing in git says another machine finished a merged change, so closing
    it here would archive it and run its deploy again."""
    root = pr._repo(tmp_path)
    pr._proposed(root, capsys, monkeypatch)
    pr._merge(tmp_path, remote, fake, NAME)
    code, out, _ = _checkout(_second(tmp_path), "001", capsys)
    assert code == 0 and "holds its Close or Drop already" in out and "deploy again" in out, out


# ---------------------------------------------------------------- the readers


def test_every_reader_finds_it(tmp_path, capsys, monkeypatch) -> None:
    """R20: `status`, `preflight`, `base` and the factory's `find_change()` each find the change as
    they find one `new` made."""
    root = pr._repo(tmp_path, LOCAL)
    tree, _ = _pushed(root)
    intent = tree / ".sdlc" / "work" / NAME / "intent.md"
    text = intent.read_text(encoding="utf-8")
    intent.write_text(text.replace("stage: shipped", "stage: build", 1), encoding="utf-8")
    _git(tree, "commit", "-q", "-am", "still building")
    _git(root, "push", "-q", "origin", NAME)
    second = _second(tmp_path)
    assert _checkout(second, "001", capsys)[0] == 0
    found = {}
    for home in (root, second):
        made = _tree(home)
        status = _status(home, capsys, monkeypatch)
        lines = [ln.partition("·")[0] for ln in status.splitlines() if "001  T1 build" in ln]
        assert sdlc.cmd_base(made, "001") == 0
        base = json.loads(capsys.readouterr().out)
        sdlc.cmd_preflight(made, "001")
        preflight = json.loads(capsys.readouterr().out)
        folder, why = _factory().find_change(made, "001")
        assert folder == made / ".sdlc" / "work" / NAME and why is None
        found[home] = (lines, sorted(base), sorted(preflight))
    assert found[root] == found[second] and len(found[root][0]) == 1


def _factory():
    import importlib.util

    path = pr.ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    spec = importlib.util.spec_from_file_location("factory_checkout", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_a_hand_pushed_change_closes_here(tmp_path, capsys, monkeypatch) -> None:
    """R21: with `land` unset, close lands it on the local base branch as one `new` made."""
    _pushed(pr._repo(tmp_path, LOCAL))
    second = _second(tmp_path)
    assert _checkout(second, "001", capsys)[0] == 0
    code, out = pr._close(second, "001", capsys, monkeypatch)
    assert code == 0, out
    assert pr._line(second, "main")[:2] == [f"Close {NAME}", f"ship {NAME}"]
    assert not _tree(second).exists() and _git(second, "branch", "--list", NAME) == ""


@pytest.mark.portable
def test_no_rule_grants_it() -> None:
    """R22: it asks each time: no allow list holds it, and no skill's grant does."""
    assert "checkout" in sdlc.COMMANDS and "checkout" not in sdlc.READ_ONLY
    assert not [r for r in sdlc.ALLOW_RULES if "sdlc.py checkout" in r]
    for path in [*pr.ROOT.glob("skills/*/SKILL.md"), *pr.ROOT.glob("plugins/*/skills/*/SKILL.md")]:
        head = path.read_text(encoding="utf-8").split("---", 2)[1]
        assert "sdlc.py checkout" not in head and "sdlc.py *" not in head, path


# ---------------------------------------------------------------- finding it


def _status(root: Path, capsys, monkeypatch) -> str:
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    capsys.readouterr()
    assert sdlc.main() == 0
    return capsys.readouterr().out


def test_status_lists_a_change_only_the_remote_has(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R23: one line for a branch here only as the remote's, after Train and before Problems and
    Stalled; none for one with a worktree, one closed on the remote's base, one dropped on the local
    one or a branch that is no change's; and nothing is fetched."""
    root = pr._repo(tmp_path, LOCAL)
    for slug in ("thing", "checked", "closed", "dropped"):
        _pushed(root, slug)
    _git(root, "push", "-q", "origin", "main:refs/heads/topic")
    second = _second(tmp_path)
    pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"x.txt": "x\n"}, "Close 003-closed")
    _git(second, "fetch", "-q", "origin")
    _git(second, "commit", "-q", "--allow-empty", "-m", "Drop 004-dropped")
    assert _checkout(second, "002", capsys)[0] == 0
    train = {"changes": [], "running": True, "command": None}
    monkeypatch.setattr(sdlc, "train_of", lambda home: train)
    ran = pr._spied(monkeypatch)
    out = _status(second, capsys, monkeypatch)
    assert ran and not [a for a in ran if {"fetch", "ls-remote", "pull"} & set(a[:1])]
    listed = out.partition("■ On the remote: ")[2].split("\n\n")[0]
    assert listed == "1\n    001-thing → sdlc.py checkout 001"
    assert out.index("■ Train") < out.index("■ On the remote") < out.index("■ Problems")
    # Where every change has a worktree, there is no section.
    assert "■ On the remote" not in _status(root, capsys, monkeypatch)
