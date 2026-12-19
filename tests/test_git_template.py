"""Every git repo the suite makes is made from an empty template (467): `tests/conftest.py` sets
`GIT_TEMPLATE_DIR` once a session, so an init writes no sample hooks, no `description` and no
`info/exclude`, in the test's own process and in every child it starts, while `hooks/` and
`info/` are still there for a test or script that writes into them."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.portable


def _shape(git_dir: Path) -> None:
    """A git dir made from the suite's template: no file the default template copies, and its
    two folders still there."""
    assert not list((git_dir / "hooks").glob("*.sample"))
    assert not (git_dir / "description").exists()
    assert not (git_dir / "info" / "exclude").exists()
    assert (git_dir / "hooks").is_dir()
    assert (git_dir / "info").is_dir()


def test_the_template_is_set_and_holds_no_file() -> None:
    folder = Path(os.environ["GIT_TEMPLATE_DIR"])
    assert folder.is_dir()
    assert [p for p in folder.rglob("*") if p.is_file()] == []


def test_an_init_in_a_test_writes_no_sample_hook(tmp_path: Path) -> None:
    subprocess.run(["git", "init", "-q", str(tmp_path / "r")], check=True)
    subprocess.run(["git", "init", "-q", "--bare", str(tmp_path / "b.git")], check=True)
    _shape(tmp_path / "r" / ".git")
    _shape(tmp_path / "b.git")


def test_an_init_in_a_child_writes_no_sample_hook(tmp_path: Path) -> None:
    script = "import subprocess, sys; subprocess.run(['git', 'init', '-q', sys.argv[1]])"
    subprocess.run([sys.executable, "-c", script, str(tmp_path / "r")], check=True)
    _shape(tmp_path / "r" / ".git")


def test_a_hook_written_into_a_new_repo_runs(tmp_path: Path) -> None:
    root = tmp_path / "r"
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    hook = root / ".git" / "hooks" / "pre-commit"
    hook.write_text("#!/bin/sh\necho refused >&2\nexit 1\n", encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    done = subprocess.run(
        ["git", "-C", str(root), "commit", "-q", "--allow-empty", "-m", "x"],
        capture_output=True,
        encoding="utf-8",
    )
    if sys.platform != "win32":
        assert done.returncode == 1 and "refused" in done.stderr
