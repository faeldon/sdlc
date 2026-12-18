"""Why two gates running at once never remove each other's scratch repos (444): every pytest
session numbers its own folder under the shared `pytest-of-<user>`, and a session that ends
removes the older ones, but never one holding a `.lock`, which a session keeps in its folder for
as long as it runs. The leading suspect for the vanished scratch repos, ruled out here."""

from __future__ import annotations

import getpass
import os
import subprocess
import sys
from pathlib import Path


def test_a_finishing_session_never_removes_a_live_sessions_temp_folder(tmp_path: Path):
    """A real pytest session, keeping one folder, ends beside a live session's folder (its
    `.lock` held) and a finished one's (none): its cleanup removes the finished one, so it ran,
    and leaves the live one's scratch repo as it was."""
    root = tmp_path / "temp" / f"pytest-of-{getpass.getuser()}"
    live, finished = root / "pytest-0", root / "pytest-1"
    for folder in (live, finished):
        (folder / "repo").mkdir(parents=True)
    (live / ".lock").write_text(str(os.getpid()), encoding="utf-8", newline="\n")
    suite = tmp_path / "suite"
    suite.mkdir()
    (suite / "pytest.ini").write_text("[pytest]\n", encoding="utf-8", newline="\n")
    (suite / "test_one.py").write_text(
        "def test_one(tmp_path):\n    (tmp_path / 'f').write_text('x')\n",
        encoding="utf-8",
        newline="\n",
    )
    done = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"]
        + ["-o", "tmp_path_retention_count=1", "test_one.py"],
        cwd=suite,
        env=os.environ | {"PYTEST_DEBUG_TEMPROOT": str(tmp_path / "temp")},
        capture_output=True,
        encoding="utf-8",
    )
    assert done.returncode == 0, done.stdout + done.stderr
    assert (root / "pytest-2").is_dir(), "the session numbered no folder of its own"
    assert not finished.exists(), "the session's cleanup never ran"
    assert (live / "repo").is_dir()
