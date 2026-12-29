"""657: which tests a round's changed paths reach, read from the map `tests/impact_map.py build`
writes.

Under `pytest --round` (`conftest.py`), after `round_gate.deselect()`, `narrow()` deselects every
test the map holds none of whose reads is a line of `SDLC_CHANGED`. A test's reads are the repo
files it ran, opened or listed, in its own process or a Python child, and its own file. Nothing
narrows, and the round is exactly 445's, unless `usable()` says the map may: it reads, its commit
is an ancestor of the round's fork (`SDLC_FORK`), it was built within `MAX_AGE`, `SDLC_CHANGED`
is set, and every changed path is one the map knows and none is in `REACHES_ALL`. A test the map
lacks, the static tests (`static_gate.STATIC`), the tests of the shape files in `ALWAYS_FILES` and
a test the map flags `whole` always run.

The map is `MAP_FILE` in the git common dir, which every worktree shares and no tree holds. It is
rebuilt by hand, from a checkout whose base branch is current, within `MAX_AGE`, while no gate
runs: `uv run --group dev --with coverage python tests/impact_map.py build`. `MAP_ENV` set to a
path names another file, the ancestry check then the namer's (the remote runner's, which is
carried the map the helper checked: `remote_gate.py`); set but empty, no map, as every test's own
children see it (`conftest.py`). Standard library and `tests/` alone; it writes nothing.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import subprocess
from pathlib import Path

import static_gate

MAP_FILE = "impact-map.json"
MAP_ENV = "SDLC_IMPACT_MAP"
VERSION = 1
MAX_AGE = dt.timedelta(days=2)
# A test that listed this many of the repo's directories reads the whole repo, as one that listed
# its root does.
WHOLE_DIRS = 20
STAMP = "%Y-%m-%dT%H:%M:%SZ"
COMMIT = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")
# A change to any of these can change which tests run, or how, so a round touching one narrows
# nothing. `test_every_gate_module_reaches_all` holds it to every `tests/` module the gate imports.
REACHES_ALL: tuple[str, ...] = (
    "check.sh",
    "pyproject.toml",
    "uv.lock",
    ".github/workflows/gate.yml",
    "tests/conftest.py",
    "tests/fake_gh.py",
    "tests/round_gate.py",
    "tests/static_gate.py",
    "tests/failed_gate.py",
    "tests/remote_gate.py",
    "tests/impact_gate.py",
    "tests/impact_map.py",
)
# The files whose tests read the repo's source by its shape, and are fast: never narrowed.
ALWAYS_FILES: tuple[str, ...] = tuple(
    sorted(
        {
            *static_gate.files(),
            "tests/test_defaults.py",
            "tests/test_windows.py",
            "tests/test_modules.py",
            "tests/test_output_checks.py",
        }
    )
)


def now() -> dt.datetime:
    """The wall clock, in UTC."""
    return dt.datetime.now(dt.UTC)


def _number(value: object) -> bool:
    return isinstance(value, int | float) and not isinstance(value, bool) and value >= 0


def _shaped(data: object) -> bool:
    """Whether `data` is a map of this `VERSION`, each read an index into its `files`."""
    if not isinstance(data, dict) or data.get("version") != VERSION:
        return False
    files, tests = data.get("files"), data.get("tests")
    if not isinstance(data.get("commit"), str) or not COMMIT.match(data["commit"]):
        return False
    if not isinstance(data.get("built"), str) or not isinstance(files, list):
        return False
    if not all(isinstance(f, str) for f in files) or not isinstance(tests, dict):
        return False
    n = len(files)
    for record in tests.values():
        if not isinstance(record, dict) or not isinstance(record.get("whole"), bool):
            return False
        reads = record.get("reads")
        if not _number(record.get("seconds")) or not isinstance(reads, list):
            return False
        if not all(isinstance(i, int) and not isinstance(i, bool) and 0 <= i < n for i in reads):
            return False
    return True


def load(path: Path) -> dict | None:
    """The map at `path`, or the one a carried file holds under `map` (`remote_gate.py`); None
    for anything that won't read as one: missing, not JSON, another `version`, another shape."""
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if isinstance(data, dict) and set(data) == {"map", "changed"}:
        data = data["map"]
    return data if _shaped(data) else None


def built_at(m: dict) -> dt.datetime | None:
    """When the map was built, or None when its time won't read."""
    try:
        return dt.datetime.strptime(m["built"], STAMP).replace(tzinfo=dt.UTC)
    except (KeyError, TypeError, ValueError):
        return None


def _git(root: Path, env, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=root, env=dict(env), capture_output=True,
                          text=True, encoding="utf-8", errors="replace")  # fmt: skip


def usable(
    m: dict | None,
    changed: list[str] | None,
    fork: str | None,
    root: Path,
    at: dt.datetime,
    named: bool = False,
    env=os.environ,
) -> str | None:
    """Why map `m` can't narrow a round on `changed` (`SDLC_CHANGED`'s lines) forked at `fork`
    (`SDLC_FORK`), checked in `root` at `at`, or None when it can. A map `named` by `MAP_ENV`
    skips the ancestry check, which its namer made."""
    if m is None:
        return "no map that reads"
    if changed is None:
        return "SDLC_CHANGED is unset"
    built = built_at(m)
    if built is None:
        return "the map's build time won't read"
    if built > at:
        return "the map's build time is in the future"
    if at - built > MAX_AGE:
        return f"the map is older than {MAX_AGE.days} days: rebuild it"
    if reach := sorted(set(changed) & set(REACHES_ALL)):
        return f"{reach[0]} changed, which reaches every test"
    known = set(m["files"])
    if unknown := sorted(p for p in changed if p not in known):
        return f"{unknown[0]} is a path the map doesn't know"
    if named:
        return None
    if not fork:
        return "SDLC_FORK is unset"
    done = _git(root, env, "merge-base", "--is-ancestor", m["commit"], fork)
    if done.returncode:
        return "the map's commit isn't an ancestor of the round's fork"
    return None


def where(env, root: Path) -> tuple[Path | None, bool, str]:
    """The map's file, whether `MAP_ENV` named it, and, when there is none, why."""
    if MAP_ENV in env:
        told = env[MAP_ENV]
        return (Path(told), True, "") if told else (None, False, f"{MAP_ENV} is empty: no map")
    done = _git(root, env, "rev-parse", "--path-format=absolute", "--git-common-dir")
    if done.returncode or not done.stdout.strip():
        return None, False, "the git common dir couldn't be read"
    return Path(done.stdout.strip()) / MAP_FILE, False, ""


def changed_of(env) -> list[str] | None:
    """`SDLC_CHANGED`'s paths, one a line, or None when it is unset."""
    told = env.get("SDLC_CHANGED")
    return None if told is None else [line for line in told.splitlines() if line]


def ruling(env, root: Path, at: dt.datetime | None = None) -> tuple[dict | None, str]:
    """The map a round in `root` under `env` narrows by, or None and why it narrows nothing."""
    changed = changed_of(env)
    if changed is None:
        return None, "SDLC_CHANGED is unset"
    path, named, why = where(env, root)
    if path is None:
        return None, why
    m = load(path)
    why = usable(m, changed, env.get("SDLC_FORK"), root, at or now(), named, env)
    return (None, why) if why else (m, "")


def file_of(test: str) -> str:
    """A test id's file."""
    return test.split("::", 1)[0]


def cut(m: dict, changed: list[str]) -> set[str]:
    """The ids of the tests map `m` holds that `changed` reaches none of: neither the test's own
    file nor any of its reads, and the test neither `whole`, static nor in `ALWAYS_FILES`."""
    paths = set(changed)
    index = {path: i for i, path in enumerate(m["files"])}
    hit = {index[p] for p in paths if p in index}
    always, static = set(ALWAYS_FILES), set(static_gate.STATIC)
    out = set()
    for test, record in m["tests"].items():
        file = file_of(test)
        if record["whole"] or file in always or test in static or file in paths:
            continue
        if hit.isdisjoint(record["reads"]):
            out.add(test)
    return out


def narrow(items: list, m: dict, changed: list[str]) -> tuple[list, list]:
    """`items` split into those a round keeps and those the map cuts, each in its order."""
    out = cut(m, changed)
    kept = [i for i in items if i.nodeid not in out]
    return kept, [i for i in items if i.nodeid in out]


def shares(m: dict, changed: list[str]) -> dict[str, float]:
    """For each file the map holds tests of, the share of their seconds `changed` keeps: 1.0 when
    nothing is cut, 0.0 when everything is; by count where the seconds sum to nothing."""
    out = cut(m, changed)
    total: dict[str, float] = {}
    kept: dict[str, float] = {}
    counts: dict[str, list[int]] = {}
    for test, record in m["tests"].items():
        file = file_of(test)
        total[file] = total.get(file, 0.0) + record["seconds"]
        count = counts.setdefault(file, [0, 0])
        count[1] += 1
        if test not in out:
            kept[file] = kept.get(file, 0.0) + record["seconds"]
            count[0] += 1
    return {
        f: (kept.get(f, 0.0) / total[f]) if total[f] else counts[f][0] / counts[f][1] for f in total
    }
