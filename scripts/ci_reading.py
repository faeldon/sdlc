"""ci_reading — whether CI on the base branch's tip is red.

Read through the tracker's optional `ci()`, never by core calling a service. The tip is the
remote-tracking ref (`refs/remotes/<release.remote>/<git.base>`), the commit CI ran on. `status`
names a red one under Problems (`ci_problem()`), ship's question says it, and the factory's
landing makes it a signal. Each reading is cached in `sdlc-ci.json` in the git common dir
(`CI_CACHE`), state like the update cache, never in a tree, keyed by the tip's branch and sha:
`status` reaches the network at most once in `CI_EVERY` per tip, a landing (ship's preflight and
question) once in `CI_FRESH`. A CI the tracker can't read is `unknown`, never red: no base branch,
no tracking ref, no tracker, a tracker that reads no CI or can't run here, or one that raises,
which is `unknown` with its reason, and nothing is cached for it. `CI_FAILED` is a copy of the
GitHub tracker's `CI_RED`, pinned by `tests/test_base_ci.py`. The cache's write is a temp file and
`os.replace`, as the update cache's.

`sdlc.py` loads this file by path, as it loads `closing.py`, and binds `sdlc` here to a live view
of its own names right after: every name this code shares with the rest of the script
(`_ledger_dir`, `_git`, `tracker`, `_checked_now`) is read as `sdlc.<name>` when it runs, so a
test's stand-in on the loaded `sdlc` module reaches it. `sdlc.py` calls this file's names as
`ci_reading.<name>` (`status` reads `ci_problem()` of `base_ci()`, `preflight` and ship's question
`base_ci()` and `_ci_red_at()`), and the tests as `sdlc.ci_reading.<name>`. `sdlc` is unbound while
this file loads, so nothing evaluated at load (a default argument, a module-level statement) may
read it.

The line between here and `sdlc.py` is a rule `tests/test_modules.py` holds: a function lives here
when it is one of this job's named entries, or when only code here calls it; anything `sdlc.py`
(or another module bound to it) also calls stays there.
"""

from __future__ import annotations

import json
import os
from contextlib import suppress
from datetime import UTC, datetime
from pathlib import Path

sdlc = None  # sdlc.py's own names, bound by sdlc.py right after it loads this file


# The base branch's CI reading: a write with no WAIT, state like the main lock, in the git common
# dir, dirtying no checkout.
CI_CACHE = "sdlc-ci.json"
CI_EVERY = 600  # seconds a reading serves `status`
CI_FRESH = 60  # seconds a reading serves ship's preflight and question, one landing's worth
CI_TIMEOUT = 10  # seconds the tracker's call is given
CI_STATES = ("red", "green", "pending", "unknown")
# A run's conclusions that make it a failure, as the tracker interface words them: a copy of the
# GitHub tracker's `CI_RED`, pinned by `tests/test_base_ci.py`.
CI_FAILED = ("failure", "timed_out", "startup_failure")


def _ci_cache_path(root: Path) -> Path | None:
    where = sdlc._ledger_dir(root)
    return where / CI_CACHE if where else None


def _read_ci_cache(root: Path, branch: str, sha: str, max_age: float) -> dict | None:
    """The cached reading of `branch` at `sha`, or None when there is none, it won't read, it is
    of another branch or commit, or it is `max_age` seconds old or more (or dated ahead of now)."""
    path = _ci_cache_path(root)
    try:
        data = json.loads(path.read_text(encoding="utf-8")) if path else None
        checked = datetime.fromisoformat(data["checked"]).timestamp()
        reading = data["reading"]
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        return None
    age = datetime.now(UTC).timestamp() - checked
    if not 0 <= age < max_age or (data.get("branch"), data.get("sha")) != (branch, sha):
        return None
    return reading if isinstance(reading, dict) else None


def _write_ci_cache(root: Path, branch: str, sha: str, reading: dict) -> None:
    path = _ci_cache_path(root)
    if path is None:
        return
    data = {"branch": branch, "sha": sha, "checked": sdlc._checked_now(), "reading": reading}
    with suppress(OSError):
        tmp = path.with_name(f"{CI_CACHE}.{os.getpid()}.tmp")
        tmp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")
        os.replace(tmp, path)


def base_ci(home: Path, cfg: dict, max_age: float) -> dict:
    """CI on the base branch's tip: `{"state", "branch", "sha", "runs", "failed", "url", "why"}`,
    `failed` the red runs' names and `url` the first one's. A reading under `max_age` seconds old
    for the same tip comes from `CI_CACHE`; else the tracker's `ci()` is called, given
    `CI_TIMEOUT`, and its reading cached. `unknown`, with why, and nothing called, without a base
    branch, its tracking ref, a tracker, a tracker that reads CI, or one that can run here. A
    tracker that raises is `unknown` too, and nothing is cached for it."""
    trunk, remote = cfg["git"]["base"], cfg["release"]["remote"]
    out = {"state": "unknown", "branch": trunk, "sha": None, "runs": [], "failed": [],
           "url": None, "why": None}  # fmt: skip
    if not trunk:
        return out | {"why": "no git.base"}
    sha = sdlc._git(
        home, "rev-parse", "-q", "--verify", f"refs/remotes/{remote}/{trunk}^{{commit}}"
    )
    if not sha:
        return out | {"why": f"no {remote}/{trunk} tracking ref"}
    out["sha"] = sha
    target = cfg["archive"]["target"]
    if target == "none":
        return out | {"why": "archive.target is none"}
    t = sdlc.tracker(home, cfg)
    read = getattr(t, "ci", None)
    if read is None:
        return out | {"why": f"the {target} tracker reads no CI"}
    reading = _read_ci_cache(home, trunk, sha, max_age)
    if reading is None:
        if why := t.unavailable():
            return out | {"why": why}
        try:
            reading = read(trunk, sha, CI_TIMEOUT)
        except Exception as e:  # a tracker's bug is unknown CI, never a crash in status
            return out | {"why": f"the tracker's ci() raised {type(e).__name__}: {e}"}
        if not isinstance(reading, dict) or reading.get("state") not in CI_STATES:
            return out | {"why": "the tracker's ci() gave no reading"}
        _write_ci_cache(home, trunk, sha, reading)
    runs = [r for r in reading.get("runs") or [] if isinstance(r, dict)]
    failed = (
        [r for r in runs if r.get("conclusion") in CI_FAILED] if reading["state"] == "red" else []
    )
    return out | {
        "state": reading["state"],
        "runs": runs,
        "failed": [str(r.get("name") or "a workflow") for r in failed],
        "url": next((r["url"] for r in failed if r.get("url")), None),
        "why": reading.get("why"),
    }


def _ci_red_at(reading: dict) -> str:
    return f"CI is red at {(reading['sha'] or '')[:7]}"


def ci_problem(reading: dict, remote: str) -> dict | None:
    """Status's Problems entry for a red `base_ci()` reading, or None for any other state."""
    if reading["state"] != "red":
        return None
    detail = _ci_red_at(reading)
    detail += f" ({', '.join(reading['failed'])})" if reading["failed"] else ""
    detail += f": {reading['url']}" if reading["url"] else ""
    return {"dir": f"{remote}/{reading['branch']}", "detail": detail}
