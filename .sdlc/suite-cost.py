# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""This repo's suite record for `/sdlc:retro`: what the last full run of the suite took, and what
each code unit cost it in processes.

Named in `.sdlc/config.toml` alone, `times` under `retro.test_times` and `processes` under
`retro.indicators`, so only `sdlc.py retro` in this repo runs it. It reads the two files
`tests/suite_tally.py build` leaves in the git common dir, never runs the suite, and writes nothing:

- `times` prints the kept JUnit report alone;
- `processes` prints the record's rows as JSON Lines, unit `test processes`: the `TOP` code units
  by count, then the tests' own starts (`tests/`) and each stand-in program's.

Either refuses a record that is missing, won't read, or is older than `MAX_AGE`: it prints nothing
on stdout, says why on stderr and exits 1, so the retrospective reads `failed`, never old figures.
The record is built by hand, within two days of a retrospective.
"""

from __future__ import annotations

import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

# The record's files in the git common dir, its version and its age limit: copies of
# `tests/suite_tally.py`'s, pinned by `tests/test_suite_cost.py`.
JUNIT_FILE = "suite-junit.xml"
RECORD_FILE = "suite-record.json"
VERSION = 1
MAX_AGE = dt.timedelta(days=2)
STAMP = "%Y-%m-%dT%H:%M:%SZ"
UNIT = "test processes"
# The units kept, cut so every row at its widest stays under the retrospective's
# `EVIDENCE_LIMIT` (pinned by `tests/test_suite_cost.py`).
TOP = 30


def common_dir(cwd: Path) -> Path:
    done = subprocess.run(
        ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=cwd,
        capture_output=True, encoding="utf-8", check=True,
    )  # fmt: skip
    return Path(done.stdout.strip())


def read_record(common: Path, now: dt.datetime) -> tuple[dict | None, str | None]:
    """The record, `(record, None)`, while it reads whole and is at most `MAX_AGE` old; else
    `(None, why)`."""
    path = common / RECORD_FILE
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
        built = dt.datetime.strptime(record["built"], STAMP).replace(tzinfo=dt.UTC)
        units, stand_ins = record["units"], record["stand_ins"]
    except FileNotFoundError:
        return None, f"no suite record at {path}: run `tests/suite_tally.py build`"
    except (OSError, ValueError, TypeError, KeyError) as error:
        return None, f"the suite record at {path} won't read: {error}"
    if record.get("version") != VERSION or not isinstance(units, dict) or not isinstance(
            stand_ins, dict):  # fmt: skip
        return None, f"the suite record at {path} isn't version {VERSION}: rebuild it"
    if now - built > MAX_AGE:
        return None, f"the suite record is older than {MAX_AGE.days} days: rebuild it"
    return record, None


def times(common: Path, now: dt.datetime, out) -> int:
    """The kept JUnit report, through `out`, while the record is fresh."""
    _, why = read_record(common, now)
    if why is None:
        try:
            report = (common / JUNIT_FILE).read_text(encoding="utf-8")
        except OSError as error:
            why = f"the suite's JUnit report won't read: {error}"
    if why is not None:
        print(why, file=sys.stderr)
        return 1
    out(report)
    return 0


def rows(record: dict, top: int = TOP) -> str:
    """The record as indicator rows: the `top` units by count, then `tests/`, then each stand-in."""
    units = {k: v for k, v in record["units"].items() if k != "tests/"}
    ranked = sorted(units, key=lambda k: (-units[k], k))[:top]
    named = [(k, units[k]) for k in ranked]
    if "tests/" in record["units"]:
        named.append(("tests/", record["units"]["tests/"]))
    named += sorted(record["stand_ins"].items())
    return "".join(json.dumps({"name": k, "value": v, "unit": UNIT}) + "\n" for k, v in named)


def processes(common: Path, now: dt.datetime, out) -> int:
    """The record's rows, through `out`, while it is fresh."""
    record, why = read_record(common, now)
    if why is not None:
        print(why, file=sys.stderr)
        return 1
    out(rows(record))
    return 0


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    commands = {"times": times, "processes": processes}
    if len(args) != 1 or args[0] not in commands:
        print("usage: suite-cost.py times | processes", file=sys.stderr)
        return 2
    try:
        common = common_dir(Path.cwd())
    except (OSError, subprocess.CalledProcessError) as error:
        print(f"not in a git repo: {error}", file=sys.stderr)
        return 1
    return commands[args[0]](common, dt.datetime.now(dt.UTC), sys.stdout.write)


if __name__ == "__main__":
    sys.exit(main())
