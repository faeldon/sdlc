"""The host's own command as a tracker: for one the plugin can't know about.

`archive.command` archives a landed change's folder and prints where it put it. It numbers
nothing and has no live view: the change is mirrored once, at close.

Loaded by path from `sdlc.py` (`tracker()`), only when `archive.target = "command"`.
"""

from __future__ import annotations

import ntpath
import os
import posixpath
import shlex
import shutil
import subprocess
import sys
from pathlib import Path


def _sh(command: str) -> list[str]:
    """A copy of `sdlc.py`'s `_sh()`, since a tracker never imports it, pinned to it by a test:
    `archive.command` through `sh -c`, `/bin/sh` or on Windows Git for Windows' `sh`, never
    `cmd.exe`. Raises OSError when Windows has none."""
    if os.name != "nt":
        return ["/bin/sh", "-c", command]
    found = shutil.which("sh")
    if found is None:
        raise OSError("no sh on PATH: install Git for Windows, whose sh runs a host's commands")
    return [found, "-c", command]


def host_env(
    env: dict[str, str] | None = None,
    prefix: str | None = None,
    base_prefix: str | None = None,
    platform: str | None = None,
) -> dict[str, str]:
    """A copy of `sdlc.py`'s `host_env()`, since a tracker never imports it, pinned to it by a
    test: `env` (`os.environ`) without the running script's own virtual environment (332)."""
    out = dict(os.environ if env is None else env)
    prefix = sys.prefix if prefix is None else prefix
    base_prefix = sys.base_prefix if base_prefix is None else base_prefix
    if prefix == base_prefix:
        return out
    flavour = ntpath if (os.name if platform is None else platform) == "nt" else posixpath

    def norm(path: str) -> str:
        return flavour.normcase(flavour.normpath(path))

    own = norm(prefix)
    under = own.rstrip(flavour.sep) + flavour.sep

    def named(name: str) -> list[str]:
        if flavour is ntpath:
            return [k for k in out if k.upper() == name]
        return [name] if name in out else []

    for key in named("VIRTUAL_ENV"):
        if out[key] and norm(out[key]) == own:
            del out[key]
    for key in named("PATH"):
        kept = [
            p
            for p in out[key].split(flavour.pathsep)
            if not p or (norm(p) != own and not norm(p).startswith(under))
        ]
        out[key] = flavour.pathsep.join(kept)
    return out


class Tracker:
    numbers = False

    def __init__(self, home: Path, cfg: dict) -> None:
        self.home = home
        self.cfg = cfg

    def unavailable(self) -> str | None:
        return (
            None if self.cfg["archive"]["command"] else "archive.target is command, but no command"
        )

    def readiness(self) -> list[tuple[str, str, str]]:
        return []

    def lookup(self, field: str) -> tuple[list[str] | None, str | None]:
        return None, "the host's command has no lookups"

    def sync(self, change: dict) -> dict:
        return {"nothing": "the host's command archives at close only"}

    def archive(self, change: dict) -> tuple[str | None, str | None]:
        """(where, None) when the host's command exits 0 and prints where it put the change."""
        command = self.cfg["archive"]["command"].format(
            dir=shlex.quote(str(change["folder"])),
            id=change["id"],
            slug=change["slug"],
            sha=change["sha"],
        )
        try:
            ran = subprocess.run(
                _sh(command), cwd=self.home, capture_output=True, encoding="utf-8",
                errors="replace", env=host_env(),
            )  # fmt: skip
        except OSError as e:
            return None, f"archive.command didn't run: {e}"
        lines = [ln.strip() for ln in ran.stdout.splitlines() if ln.strip()]
        if ran.returncode != 0 or not lines:
            why = ran.stderr.strip() or "it printed nowhere"
            return None, f"archive.command exited {ran.returncode}: {why}"
        return lines[-1], None


def make(home: Path, cfg: dict) -> Tracker:
    return Tracker(home, cfg)
