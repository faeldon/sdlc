"""updates — whether a newer release is out, and what this host runs to take it.

The SessionStart hook in `hooks/hooks.json` runs `sdlc.py update --hook` (`cmd_update()`), which
only advises: it prints one line or nothing, never updates, and is exit 0 whatever happens, a
broken check included. The line is the release's, else setup's (`sdlc.setup_nudge()`). The check
(`check_update()`) is one `git ls-remote` on the running manifest's `repository` and one
`claude plugin list --json`, at most once in `UPDATE_EVERY` seconds, a day: the answer is cached in
`sdlc-update.json` in the git common dir (`UPDATE_CACHE`), state like the main lock, never in a
tree, and a failure is cached too, as `latest: null` with its reason, so it is retried tomorrow,
not at every session. `status` reads only that cache (`update_nudge()`) and runs nothing. A plugin
read in place from a clone (its root has `.git`, `sdlc.in_place()`) is never told to update, and is
never checked. `update --installed` (`installed_check()`) is setup's restart check: no network, no
cache. With no flag, `update_report()` is `/sdlc:update`'s JSON, the steps in the order they run.

The readers of the plugin's installs (`release_source()`, `in_place()`, `plugin_installs()`, the
one reader of `claude plugin list`, `most_specific()`) stay in `sdlc.py`, since `retro.py` and
`upstream.py` read them too, as does `_checked_now()`, which the CI cache shares.

`sdlc.py` loads this file by path, as it loads `closing.py`, and binds `sdlc` here to a live view
of its own names right after: every name this code shares with the rest of the script
(`_ledger_dir`, `plugin_version`, `_older`, the install readers …) is read as `sdlc.<name>` when it
runs, so a test's stand-in on the loaded `sdlc` module reaches it. `sdlc.py` calls this file's
names as `updates.<name>` (`status` reads `update_nudge()`, `cli_update` runs `cmd_update()`), and
the tests as `sdlc.updates.<name>`. `sdlc` is unbound while this file loads, so nothing evaluated
at load (a default argument, a module-level statement) may read it.

The line between here and `sdlc.py` is a rule `tests/test_modules.py` holds: a function lives here
when it is one of this job's named entries, or when only code here calls it; anything `sdlc.py`
(or another module bound to it) also calls stays there.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
from contextlib import suppress
from datetime import UTC, datetime
from pathlib import Path

sdlc = None  # sdlc.py's own names, bound by sdlc.py right after it loads this file


# The update check's answer: a write with no WAIT, state like the main lock, in the git common
# dir, dirtying no checkout.
UPDATE_CACHE = "sdlc-update.json"
UPDATE_EVERY = 24 * 3600  # seconds between two network checks
RELEASE_TAG_RE = re.compile(r"^refs/tags/v?(\d+\.\d+\.\d+)$")
IN_PLACE_WHY = (
    "the plugin is read in place from a clone: its version is whatever the checkout holds"
)


def latest_release(source: str | None) -> tuple[str | None, str | None]:
    """(the newest `v?X.Y.Z` tag at `source`, why there is none). One `git ls-remote`, which never
    prompts for credentials and gives up after `UPDATE_TIMEOUT`."""
    if not source:
        return None, "the plugin's manifest names no repository"
    try:
        out = subprocess.run(
            ["git", "ls-remote", "--tags", "--refs", source],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"}),
            timeout=sdlc.UPDATE_TIMEOUT,
        )
    except (OSError, subprocess.TimeoutExpired) as e:
        return None, f"git ls-remote failed: {e}"
    if out.returncode:
        said = (out.stderr.strip().splitlines() or [""])[-1]
        return None, f"git ls-remote exited {out.returncode}" + (f": {said}" if said else "")
    tags = [m[1] for ln in out.stdout.splitlines() if (m := RELEASE_TAG_RE.match(ln.split()[-1]))]
    if not tags:
        return None, f"no X.Y.Z tag at {source}"
    return max(tags, key=sdlc._semver), None


def _stale(installs: list[dict], latest: str | None) -> list[dict]:
    """The installs that apply here and are older than `latest`, one per plugin and scope, in
    the order their updates run. One read from a folder is never stale."""
    seen: dict[tuple, dict] = {}
    for i in installs:
        if i["applies"] and not i["local_source"] and sdlc._older(i["version"], latest):
            seen.setdefault((i["plugin"], i["scope"]), i)
    return list(seen.values())


def update_line(running: str | None, data: dict) -> str | None:
    """The one line the hook and `status` print from a check's `data`, or None: a newer release
    than the running copy, else the installs here older than it. None whenever it can't tell: no
    release found, no installs read, or sdlc here read from a folder."""
    latest = data.get("latest")
    installs = data.get("installs") or []
    if not latest or data.get("installs_reason"):
        return None
    top = sdlc.most_specific(installs, "sdlc")
    if top is None or top["local_source"]:
        return None
    # This form also fires when the install is already updated and only the restart is missing:
    # /sdlc:update handles that through `update`'s `restart_first`.
    if sdlc._older(running, latest):
        return f"sdlc {latest} is out (this session runs {running}): /sdlc:update"
    stale = _stale(installs, latest)
    if not stale:
        return None
    named = ", ".join(f"{i['plugin']} {i['version']} at {i['scope']} scope" for i in stale)
    return f"sdlc {latest} is out ({named}): /sdlc:update"


def _update_cache_path(root: Path) -> Path | None:
    where = sdlc._ledger_dir(root)
    return where / UPDATE_CACHE if where else None


def read_update_cache(root: Path) -> dict | None:
    """The day's check, from the git common dir; None when there is none, it won't read, it is
    older than `UPDATE_EVERY` (or dated ahead of now), or it checked another repository."""
    path = _update_cache_path(root)
    try:
        data = json.loads(path.read_text(encoding="utf-8")) if path else None
        checked = datetime.fromisoformat(data["checked"]).timestamp()
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        return None
    age = datetime.now(UTC).timestamp() - checked
    if not 0 <= age < UPDATE_EVERY or data.get("source") != sdlc.release_source():
        return None
    return data


def check_update(root: Path, home: Path, fresh: bool) -> dict:
    """The check: the day's cache unless `fresh`, else one `git ls-remote` and one
    `claude plugin list`, written to the cache (a failure cached as `latest: null` with its
    reason, so it is retried tomorrow, not at every session). Writes nothing outside a repo."""
    if not fresh and (cached := read_update_cache(root)) is not None:
        return cached
    source = sdlc.release_source()
    latest, why = latest_release(source)
    installs, installs_why = sdlc.plugin_installs(home)
    data = {
        "checked": sdlc._checked_now(),
        "source": source,
        "latest": latest,
        "reason": why,
        "installs": installs,
        "installs_reason": installs_why,
    }
    path = _update_cache_path(root)
    if path is not None:
        with suppress(OSError):
            tmp = path.with_name(f"{UPDATE_CACHE}.{os.getpid()}.tmp")
            tmp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")
            os.replace(tmp, path)
    return data


def update_nudge(root: Path) -> str | None:
    """Status's update line, from the day's cache alone: it runs nothing, and says nothing when
    there is no fresh check or the plugin is read in place."""
    if sdlc.in_place():
        return None
    data = read_update_cache(root)
    return update_line(sdlc.plugin_version(), data) if data else None


def installed_check(home: Path) -> dict:
    """Whether this session runs an older copy than is installed here: `restart_first` true when
    the sdlc install that applies at the most specific scope is newer than the running copy, None
    with a reason when it can't tell. Runs `claude plugin list`; no network, no cache."""
    out = {"running": sdlc.plugin_version(), "installed": None, "scope": None}
    out |= {"restart_first": None, "reason": None}
    if sdlc.in_place():
        return out | {"reason": IN_PLACE_WHY}
    installs, why = sdlc.plugin_installs(home)
    if why:
        return out | {"reason": why}
    top = sdlc.most_specific(installs, "sdlc")
    if top is None:
        return out | {"reason": "no sdlc install applies to this repo"}
    out |= {"installed": top["version"], "scope": top["scope"]}
    if top["local_source"]:
        return out | {"reason": "the install here is read from a folder"}
    if not (
        sdlc.SEMVER_RE.match(out["running"] or "") and sdlc.SEMVER_RE.match(top["version"] or "")
    ):
        return out | {"reason": "a version isn't X.Y.Z"}
    return out | {"restart_first": sdlc._older(out["running"], top["version"])}


def update_report(root: Path, home: Path) -> dict:
    """`update`'s JSON: the check made now (and cached), every install found, the ones in other
    repos (`elsewhere`), whether to restart first, and this host's steps, in the order they run.
    No steps while everything here is current, or the plugin is read in place."""
    running = sdlc.plugin_version()
    report = {
        "running": running,
        "latest": None,
        "checked": None,
        "in_place": sdlc.in_place(),
        "installs": [],
        "elsewhere": [],
        "restart_first": None,
        "steps": [],
        "cwd": home.as_posix(),
        "reason": None,
    }
    if report["in_place"]:
        return report | {"reason": IN_PLACE_WHY}
    data = check_update(root, home, fresh=True)
    installs = data["installs"]
    report |= {"latest": data["latest"], "checked": data["checked"], "installs": installs}
    report["reason"] = "; ".join(r for r in (data["reason"], data["installs_reason"]) if r) or None
    here = home.resolve()
    report["elsewhere"] = [
        i
        for i in installs
        if not i["applies"]
        and i["project"]
        and not i["local_source"]
        and not Path(i["project"]).is_relative_to(here)  # this repo's own worktrees
        and sdlc._older(i["version"], data["latest"])
    ]
    top = sdlc.most_specific(installs, "sdlc")
    if top and not top["local_source"] and sdlc.SEMVER_RE.match(running or ""):
        report["restart_first"] = sdlc._older(running, top["version"])
    stale = _stale(installs, data["latest"])
    if stale:
        report["steps"] = [
            f"claude plugin marketplace update {sdlc.UPDATE_MARKETPLACE}",
            *(f"claude plugin update {i['plugin']}@{sdlc.UPDATE_MARKETPLACE} --scope {i['scope']}"
              for i in stale),
            "restart Claude Code",
            "/sdlc:setup",
            "commit what setup names",
        ]  # fmt: skip
    return report


def hook_line(root: Path, home: Path) -> str | None:
    """The hook's one line, or None: the release's line, else setup's (`setup_nudge()`), worked
    out only when there is no release line, since `/sdlc:update`'s steps already run setup.
    Nothing checked or told in place or outside a repo; a setup half that fails says nothing."""
    if sdlc.in_place() or sdlc._ledger_dir(root) is None:
        return None
    line = update_line(sdlc.plugin_version(), check_update(root, home, fresh=False))
    if line:
        return line
    try:
        nudge = sdlc.setup_nudge(root)
    except Exception:  # the hook only advises: a broken setup half says nothing
        return None
    return f"sdlc setup: {nudge}" if nudge else None


def cmd_update(root: Path, home: Path, mode: str | None) -> int:
    """`--hook`: the SessionStart hook's one line as `{"systemMessage": …}`, or nothing, always
    exit 0, a broken check included. `--installed`: setup's restart check. No flag: the steps."""
    if mode == "hook":
        try:
            line = hook_line(root, home)
        except Exception:  # the hook only advises: a broken check says nothing at session start
            return 0
        if line:
            print(json.dumps({"systemMessage": line}, ensure_ascii=False))
        return 0
    found = installed_check(home) if mode == "installed" else update_report(root, home)
    print(json.dumps(found, indent=2, ensure_ascii=False))
    return 0
