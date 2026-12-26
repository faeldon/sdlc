"""590: a repo whose register is on GitHub issues, and what its fake GitHub holds of the register's
history, for the retrospective's tests (`test_retro.py`, `test_bugs.py`). Every commit is dated,
and every comment carries real ISO times, so a span's edges and a mark's time compare as GitHub's
would. GitHub is the fake `gh` in `conftest.py`, which these write the state of."""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

ON_ISSUES = '[archive]\ntarget = "github"\n[git]\npush = []\n[register]\nbackend = "issues"\n'
ON_FILE = '[archive]\ntarget = "github"\n[git]\npush = []\n'
ON_ISSUES_PR = ON_ISSUES.replace("push = []\n", 'push = []\nland = "pr"\n')


def git(root: Path, *args: str, when: str | None = None) -> str:
    """git in `root`, its commit dated `when` (`YYYY-MM-DD`, noon UTC) when given."""
    at = f"{when}T12:00:00Z" if when else None
    env = os.environ | ({"GIT_COMMITTER_DATE": at, "GIT_AUTHOR_DATE": at} if at else {})
    done = subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t", *args],
        capture_output=True, text=True, check=True, env=env, encoding="utf-8",
    )  # fmt: skip
    return done.stdout.strip()


def configure(root: Path, text: str, when: str, subject: str = "Configure") -> None:
    """`.sdlc/config.toml` set to `text` on the base branch, committed at `when`."""
    (root / ".sdlc").mkdir(parents=True, exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8", newline="\n")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", subject, when=when)


def repo(tmp_path: Path, config: str = ON_ISSUES, when: str = "2026-11-01") -> Path:
    """A repo on `main` whose first commit, at `when`, holds `config`, with a GitHub remote."""
    root = tmp_path / "repo"
    root.mkdir()
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    git(root, "init", "-q", "-b", "main")
    configure(root, config, when, "init")
    git(root, "remote", "add", "origin", "https://github.com/o/r.git")
    return root


def at(day: str, hour: int = 10) -> str:
    """`day` at `hour` UTC, as GitHub gives a time."""
    return f"{day}T{hour:02d}:00:00Z"


def mark(n: int, cid: int, body: str, made: str, edited: str | None = None,
         assoc: str = "MEMBER", who: str = "pat") -> dict:  # fmt: skip
    """A comment on issue `n` as the fake GitHub keeps one."""
    return {
        "body": body, "author": {"login": who}, "authorAssociation": assoc,
        "createdAt": made, "updatedAt": edited or made,
        "url": f"https://github.com/o/r/issues/{n}#issuecomment-{cid}",
    }  # fmt: skip


def issue(n: int, title: str, labels: list[str], comments: list[dict], body: str = "",
          state: str = "OPEN", reason: str | None = None, created: str | None = None,
          closed: str | None = None) -> dict:  # fmt: skip
    """An issue as the fake GitHub keeps one."""
    return {
        "number": n, "title": title, "url": f"https://github.com/o/r/issues/{n}",
        "state": state, "labels": [{"name": x} for x in labels], "body": body,
        "comments": comments, "reason": reason, "assignees": [], "blockedBy": [],
        "createdAt": created, "closedAt": closed,
    }  # fmt: skip


def seed(tmp_path: Path, issues: list[dict]) -> None:
    """The fake GitHub holding `issues`, its clock past every comment they hold."""
    state = {"issues": issues, "calls": [], "clock": 100}
    (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
