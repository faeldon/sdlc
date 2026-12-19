"""A host command that leaves a grandchild behind, and the check that a timeout ended it (458):
the `sh` backgrounds a long `sleep`, writes its pid, and waits on it, so killing only the `sh`
leaves the `sleep` running. POSIX only: Git for Windows' `sh` has no `$!` the test can signal.
"""

from __future__ import annotations

import os
import time
from pathlib import Path


def grandchild(folder: Path) -> tuple[str, Path]:
    """A command whose `sh` starts a `sleep 60` and waits on it, and the file it writes the
    `sleep`'s pid to."""
    pid = folder / "grandchild.pid"
    return f'sleep 60 & printf %s "$!" > "{pid.as_posix()}"; echo started; wait', pid


def alive(pid: int) -> bool:
    """Whether `pid` is a live process (signal 0); a zombie its new parent hasn't reaped yet counts
    as gone only once reaped, so the caller polls."""
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def assert_gone(pid_file: Path, within: float = 10.0) -> None:
    """Assert the grandchild `pid_file` names stops within `within` seconds, ending it either way
    so a failing test leaves nothing running."""
    pid = int(pid_file.read_text(encoding="utf-8"))
    deadline = time.monotonic() + within
    while alive(pid) and time.monotonic() < deadline:
        time.sleep(0.05)
    if alive(pid):
        os.kill(pid, 9)
        raise AssertionError(f"the timed-out command's grandchild {pid} outlived it")
