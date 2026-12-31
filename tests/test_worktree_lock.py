"""753: a change's worktree is locked against a cleanup of old worktrees, and close or drop unlocks
only its own lock as it removes it. `scripts/sdlc.py`'s `_add_worktree()` and `closing.py`'s
`_step_remove_worktree()` are the code under test."""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest
import test_checkout as co
import test_pull_request as pr

sdlc, closing = pr.sdlc, pr.sdlc.closing
_git = pr._git
LOCAL = ""


def _lock(root: Path, tree: Path) -> str | None:
    return closing.worktree_lock(root, tree)


def _remove(root: Path, tree: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(root), "worktree", "remove", str(tree)], capture_output=True, text=True
    )


def test_new_locks_the_worktree_with_a_reason_naming_the_change(tmp_path) -> None:
    """The worktree `new` makes is locked, the reason naming the change and what removes it, and
    a plain `git worktree remove` refuses it."""
    root = pr._repo(tmp_path, LOCAL, remote=False)
    assert sdlc.cmd_new(root, "thing", 1, None, worktree=True) == 0
    tree = co._tree(root)
    reason = _lock(root, tree)
    assert reason is not None and reason.startswith(sdlc.WORKTREE_LOCK), reason
    assert "001-thing" in reason and "/sdlc:close" in reason and "/sdlc:drop" in reason
    refused = _remove(root, tree)
    assert refused.returncode != 0 and tree.exists(), refused.stderr


def test_a_lock_that_fails_stops_nothing(tmp_path, capsys, monkeypatch) -> None:
    """A lock git refuses is said, and `new` goes on with its worktree made."""
    root = pr._repo(tmp_path, LOCAL, remote=False)
    real = sdlc._git_err

    def refused(where, *args):
        return "no lock here" if args[:2] == ("worktree", "lock") else real(where, *args)

    monkeypatch.setattr(sdlc, "_git_err", refused)
    assert sdlc.cmd_new(root, "thing", 1, None, worktree=True) == 0
    assert co._tree(root).is_dir() and _lock(root, co._tree(root)) is None
    assert "no lock here" in capsys.readouterr().err


def test_close_removes_its_locked_worktree(tmp_path, capsys, monkeypatch) -> None:
    """Close unlocks the change's own lock and removes the worktree."""
    root = pr._repo(tmp_path, LOCAL, remote=False)
    tree, _ = pr._shipped(root)
    assert _lock(root, tree) is not None
    code, out = pr._yes(root, "001", capsys, monkeypatch)
    assert code == 0 and "remove worktree" in out["done"], out
    assert not tree.exists()


def test_a_worktree_made_before_the_lock_still_closes(tmp_path, capsys, monkeypatch) -> None:
    root = pr._repo(tmp_path, LOCAL, remote=False)
    tree, _ = pr._shipped(root)
    _git(root, "worktree", "unlock", str(tree))
    code, out = pr._yes(root, "001", capsys, monkeypatch)
    assert code == 0 and not tree.exists(), out


def test_a_lock_someone_else_set_is_never_released(tmp_path, capsys, monkeypatch) -> None:
    root = pr._repo(tmp_path, LOCAL, remote=False)
    tree, _ = pr._shipped(root)
    _git(root, "worktree", "unlock", str(tree))
    _git(root, "worktree", "lock", "--reason", "mine, on a USB disk", str(tree))
    code, out = pr._yes(root, "001", capsys, monkeypatch)
    assert code == 1 and "remove worktree failed" in " ".join(out["refusals"]), out
    assert tree.exists() and _lock(root, tree) == "mine, on a USB disk"


def test_a_refused_removal_leaves_the_worktree_locked(tmp_path, capsys, monkeypatch) -> None:
    """Uncommitted work refuses the removal: the worktree stands, locked again as it was, and a
    rerun once the work is gone finishes the close."""
    root = pr._repo(tmp_path, LOCAL, remote=False)
    tree, _ = pr._shipped(root)
    before = _lock(root, tree)
    real = sdlc._git_err

    def dirty(where, *args):
        if args[:2] == ("worktree", "remove"):
            (tree / "loose.txt").write_text("work\n", encoding="utf-8")
        return real(where, *args)

    with monkeypatch.context() as m:
        m.setattr(sdlc, "_git_err", dirty)
        code, out = pr._yes(root, "001", capsys, monkeypatch)
    assert code == 1 and "remove worktree" in out["skipped"], out
    assert tree.exists() and _lock(root, tree) == before
    (tree / "loose.txt").unlink()
    code, out = pr._yes(root, "001", capsys, monkeypatch)
    assert code == 0 and not tree.exists(), out


def test_a_close_stopped_after_the_unlock_is_finished_by_a_rerun(
    tmp_path, capsys, monkeypatch
) -> None:
    root = pr._repo(tmp_path, LOCAL, remote=False)
    tree, _ = pr._shipped(root)
    real = sdlc._git_err

    def stopped(where, *args):
        if args[:2] == ("worktree", "remove"):
            raise pr.Stopped
        return real(where, *args)

    with monkeypatch.context() as m:
        m.setattr(sdlc, "_git_err", stopped)
        with pytest.raises(pr.Stopped):
            pr._yes(root, "001", capsys, monkeypatch)
    assert tree.exists() and _lock(root, tree) is None
    code, out = pr._yes(root, "001", capsys, monkeypatch)
    assert code == 0 and not tree.exists(), out


def test_a_dropped_change_s_locked_worktree_is_removed(tmp_path, capsys, monkeypatch) -> None:
    root = pr._repo(tmp_path, LOCAL, remote=False)
    assert sdlc.cmd_new(root, "thing", 1, None, worktree=True) == 0
    tree = co._tree(root)
    folder = tree / ".sdlc" / "work" / "001-thing"
    intent = folder / "intent.md"
    intent.write_text(
        pr.intents.written(intent.read_text(encoding="utf-8")) + "\n## Dropped\n\nNot needed.\n",
        encoding="utf-8",
    )
    assert sdlc.cmd_drop(root, "001", False) == 0, capsys.readouterr()
    code, out = pr._yes(root, "001", capsys, monkeypatch)
    assert code == 0 and not tree.exists(), out


def test_checkout_s_advice_works_on_a_locked_worktree(tmp_path) -> None:
    """The advice for a worktree whose folder is gone: the unlock it names, then the prune, take
    the locked worktree off git's list, where the prune alone leaves it."""
    root = pr._repo(tmp_path, LOCAL, remote=False)
    assert sdlc.cmd_new(root, "thing", 1, None, worktree=True) == 0
    tree = co._tree(root)
    subprocess.run(["rm", "-rf", str(tree)], check=True)
    _git(root, "worktree", "prune")
    assert "001-thing" in _git(root, "worktree", "list")
    said = sdlc._checked_out(root, "001")
    assert said is not None and f"git worktree unlock {tree.as_posix()}" in said, said
    _git(root, "worktree", "unlock", str(tree))
    _git(root, "worktree", "prune")
    assert "001-thing" not in _git(root, "worktree", "list")


def test_checkout_locks_the_worktree_it_makes(tmp_path, capsys) -> None:
    co._pushed(pr._repo(tmp_path, LOCAL))
    second = co._second(tmp_path)
    code, _, err = co._checkout(second, "1", capsys)
    assert code == 0, err
    reason = _lock(second, co._tree(second))
    assert reason is not None and reason.startswith(sdlc.WORKTREE_LOCK)


def test_a_worktree_a_failing_hook_left_is_locked(tmp_path, capsys) -> None:
    root = pr._repo(tmp_path, LOCAL)
    co._pushed(root)
    second = co._second(tmp_path)
    hook = second / ".git" / "hooks" / "post-checkout"
    hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)
    code, out, err = co._checkout(second, "001", capsys)
    assert code == 0, (out, err)
    assert _lock(second, co._tree(second)) is not None
