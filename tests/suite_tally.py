"""674: what a full run of the suite costs, by the code that starts each process. A pytest plugin
and a builder, run by hand alone, never by a gate, a runner or a landing:

    uv run --group dev python tests/suite_tally.py build

It clones the main checkout into a temp folder, checks out the tip of the base branch `sdlc.py
config` resolves (`git.base`), and runs the whole suite there once with this module as a plugin and
a JUnit report (`junit_family=xunit1`, so each case carries its `file`). It then writes
`JUNIT_FILE` and `RECORD_FILE` into the git common dir through temp files. A red suite, or any
failure before the writes, writes nothing and leaves the files that were there. The temp folder is
removed on every way out. `.sdlc/suite-cost.py` reads both for the retrospective, refusing a record
older than `MAX_AGE`.

The plugin is off unless `ENV` names a folder: imported or loaded without it, it changes nothing.
On, it wraps whatever `subprocess.Popen.__init__` is at `pytest_configure`, after `conftest.py`
has wrapped it for `posix_spawn`, and names that `__wrapped__`, so conftest's wrapper still runs
beneath it and a second import of conftest wraps nothing. Each call is counted once against a code
unit: `<path>::<top-level name>` of the first frame up the stack whose file is under `scripts/` or
`plugins/*/scripts/` and whose function isn't one of `HELPERS`, the innermost helper when there
are only helpers, and `TESTS` when there is no such frame. A start of a program in `STAND_INS` is
also counted against that stand-in's tracked name. Each process writes its own tally at session
end, so under xdist each worker does; a tally that can't be written is a warning, never a failed
session.

It counts only what the test's own process starts: a script run as a real child, through `uv run`
or `sys.executable`, starts git the tally never sees.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import subprocess
import sys
from pathlib import Path

ENV = "SUITE_TALLY_DIR"
# The record's files in the git common dir, its version and its age limit: copies of
# `.sdlc/suite-cost.py`'s, pinned by `tests/test_suite_cost.py`.
JUNIT_FILE = "suite-junit.xml"
RECORD_FILE = "suite-record.json"
VERSION = 1
MAX_AGE = dt.timedelta(days=2)
STAMP = "%Y-%m-%dT%H:%M:%SZ"
# The unit a start from test code alone counts against.
TESTS = "tests/"
# The scripts' generic call wrappers: a start through one counts against the function that called
# it, not against the wrapper every unit shares.
HELPERS = frozenset({
    "_claude", "_git", "_git_bytes", "_git_call", "_git_env", "_git_err", "_git_input",
    "_git_paths", "_git_run", "_git_said", "_git_z", "_run_own", "_sdlc",
})  # fmt: skip
# The programs the suite stands in for, by the name a test starts them as, and where each is kept.
STAND_INS = {"gh": "tests/fake_gh.py", "claude": "tests/conftest.py::FAKE_CLAUDE"}
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

_counts: dict = {"units": {}, "stand_ins": {}, "on": False}


def _prefixes(root: str) -> tuple[str, ...]:
    """The root as given and as its real path: macOS's temp folders sit behind `/private`."""
    return tuple(dict.fromkeys((os.path.abspath(root), os.path.realpath(root))))


def _rel(filename: str, prefixes: tuple[str, ...]) -> str | None:
    """`filename` relative to the root, as POSIX; None outside it."""
    full = os.path.abspath(filename)
    for prefix in prefixes:
        if full.startswith(prefix + os.sep):
            return full[len(prefix) + 1 :].replace(os.sep, "/")
    return None


def _is_script(rel: str) -> bool:
    parts = rel.split("/")
    return parts[0] == "scripts" or (len(parts) > 3 and parts[0] == "plugins" and
                                     parts[2] == "scripts")  # fmt: skip


def name_of(frame, prefixes: tuple[str, ...]) -> str:
    """The unit a start from `frame` counts against, walking up from it."""
    helper = None
    while frame is not None:
        rel = _rel(frame.f_code.co_filename, prefixes)
        if rel is not None and _is_script(rel):
            top = frame.f_code.co_qualname.split(".", 1)[0]
            if top not in HELPERS:
                return f"{rel}::{top}"
            helper = helper or f"{rel}::{top}"
        frame = frame.f_back
    return helper or TESTS


def _program(args) -> str | None:
    """The name of the program `args` starts: its first word's last path part."""
    if isinstance(args, (str, bytes, os.PathLike)):
        words = os.fsdecode(args).split() if not isinstance(args, os.PathLike) else [args]
    else:
        words = list(args)[:1]
    return os.path.basename(os.fsdecode(words[0])) if words else None


def _add(counts: dict, key: str) -> None:
    counts[key] = counts.get(key, 0) + 1


def _install(prefixes: tuple[str, ...]) -> None:
    """Wrap `Popen.__init__` as it is now, counting each call before it goes through."""
    init = subprocess.Popen.__init__

    def counted(self, args, *rest, **kwargs) -> None:
        try:
            _add(_counts["units"], name_of(sys._getframe(1), prefixes))
            program = _program(args)
            if program in STAND_INS:
                _add(_counts["stand_ins"], STAND_INS[program])
        except Exception:  # noqa: BLE001 - counting never changes what a start does
            pass
        init(self, args, *rest, **kwargs)

    counted.__wrapped__ = init
    subprocess.Popen.__init__ = counted


def pytest_configure(config) -> None:
    """The plugin, on only when `ENV` is set."""
    if not os.environ.get(ENV):
        return
    _counts["on"] = True
    _install(_prefixes(ROOT))


def pytest_sessionfinish(session) -> None:
    """This process's tally, a file of its own in `ENV`'s folder."""
    if not _counts["on"]:
        return
    try:
        name = f"{os.getpid()}-{os.urandom(4).hex()}.json"
        with open(os.path.join(os.environ[ENV], name), "x", encoding="utf-8", newline="\n") as f:
            json.dump({"units": _counts["units"], "stand_ins": _counts["stand_ins"]}, f)
    except Exception as error:  # noqa: BLE001 - a lost tally never fails the session
        sys.stderr.write(f"warning: suite_tally couldn't write its tally: {error}\n")


def sum_tallies(folder) -> dict:
    """Every process's tally in `folder`, summed by unit and by stand-in."""
    total: dict = {"units": {}, "stand_ins": {}}
    for path in sorted(Path(folder).iterdir()):
        data = json.loads(path.read_text(encoding="utf-8"))
        for part in total:
            for key, n in data[part].items():
                total[part][key] = total[part].get(key, 0) + n
    return {part: dict(sorted(counts.items())) for part, counts in total.items()}


def _git(cwd, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True,
                          encoding="utf-8", check=True).stdout  # fmt: skip


def run_suite(clone, tallies, junit, tmp) -> int:
    """The whole suite in `clone`, tallied into `tallies` with its report at `junit`, on
    `SDLC_CPUS` workers (all the cores when unset); pytest's exit."""
    env = {k: v for k, v in os.environ.items() if k != "SDLC_CHANGED"}
    env[ENV] = str(tallies)
    env["PYTHONPATH"] = os.pathsep.join(
        p for p in (os.path.join(str(clone), "tests"), env.get("PYTHONPATH", "")) if p
    )
    argv = [sys.executable, "-m", "pytest", "-q", "-p", "suite_tally", "-p", "no:cacheprovider",
            "-n", os.environ.get("SDLC_CPUS") or "auto", "--dist", "worksteal",
            f"--junitxml={junit}", "-o", "junit_family=xunit1"]  # fmt: skip
    return subprocess.run(argv, cwd=clone, env=env).returncode


def _replace(target: Path, text: str) -> None:
    temp = target.with_name(f"{target.name}.{os.getpid()}.tmp")
    try:
        temp.write_text(text, encoding="utf-8", newline="\n")
        os.replace(temp, target)
    finally:
        temp.unlink(missing_ok=True)


def build(cwd, base: str | None = None, suite=run_suite, at=None) -> int:
    """Build the record from the checkout at `cwd`: 0 once it is written, 1 when the suite is red.
    `base` stands in for the configured base branch, `suite` for `run_suite()` and `at` for the
    clock."""
    import tempfile

    common = Path(_git(cwd, "rev-parse", "--path-format=absolute", "--git-common-dir").strip())
    if base is None:
        from impact_map import base_branch

        base = base_branch(cwd)
    commit = _git(cwd, "rev-parse", "--verify", f"{base}^{{commit}}").strip()
    built = (at or dt.datetime.now(dt.UTC)).strftime(STAMP)
    with tempfile.TemporaryDirectory(prefix="suite-tally-") as tmp:
        clone, tallies, junit = Path(tmp) / "repo", Path(tmp) / "tallies", Path(tmp) / "junit.xml"
        tallies.mkdir()
        _git(cwd, "clone", "--quiet", "--no-checkout", str(common), str(clone))
        _git(clone, "checkout", "--quiet", "--detach", commit)
        code = suite(clone, tallies, junit, tmp)
        if code:
            print(f"The suite is red at {base} ({commit[:12]}), pytest exit {code}: wrote nothing.")
            return 1
        counts = sum_tallies(tallies)
        report = junit.read_text(encoding="utf-8")
    record = {"version": VERSION, "commit": commit, "built": built, **counts}
    _replace(common / JUNIT_FILE, report)
    _replace(common / RECORD_FILE, json.dumps(record, indent=2) + "\n")
    total = sum(counts["units"].values())
    print(f"Wrote {common / RECORD_FILE} at {base} ({commit[:12]}): {total} processes started "
          f"by {len(counts['units'])} units.")  # fmt: skip
    return 0


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args != ["build"]:
        print("usage: suite_tally.py build", file=sys.stderr)
        return 2
    try:
        return build(os.getcwd())
    except Exception as error:  # noqa: BLE001 - any failure writes nothing
        print(f"The record couldn't be built, so nothing was written: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
