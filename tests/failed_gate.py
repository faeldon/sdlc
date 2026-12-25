"""564: the failed test ids a red landing gate's record names, for this repo's `bisect_check`.

`./check.sh --failed` runs this file as a script and `conftest.py`'s `--failed` imports it, so the
two read the record alike; `./check.sh --failed --remote`, this repo's `[commands] bisect_remote`
(572), asks it first too, and `tests/remote_gate.py run --failed` reads the ids with `named()` here
and hands them to the runner, where no record is, in `IDS_ENV`. That remote's 75 falls back to
`bisect_check` here, as `land_remote`'s does to `check`, and the gate record names the remote that
decided an attempt on its `Remote:` line. The factory tells a bisected prefix's gate where the
train tip's red record is (`SDLC_RED_GATE`, an absolute path) and which attempt in it is red
(`SDLC_RED_ATTEMPT`).
The record keeps the last lines of that attempt's output, indented by four spaces, which here end
with pytest's `FAILED <id>` lines and its summary.

The ids are named only when the attempt's tail holds pytest's summary with `N failed` and no
error, and exactly `N` distinct `FAILED` ids, each cut at ` - ` or the end of its line. Anything
else (a variable unset, a file or attempt that can't be read, a ruff, format or validate failure,
which stops `check.sh` before pytest, fewer or more ids than the count) names none, and the whole
check runs. Standard library alone; it writes nothing.
"""

from __future__ import annotations

import os
import re
import sys

GATE_ENV, ATTEMPT_ENV = "SDLC_RED_GATE", "SDLC_RED_ATTEMPT"
# The ids themselves, one a line, where the record isn't there to read: a remote bisect's runner,
# told them in its scratch commit's message (572 R12). `conftest.py` reads them first when set.
IDS_ENV = "SDLC_FAILED_IDS"
ATTEMPT_RE = re.compile(r"^## Attempt (\d+)\s*$")
TAIL_RE = re.compile(r"^Last \d+ lines of its output:\s*$")
# pytest's last line: `2 failed, 10 passed, 3 skipped in 1.00s`, perhaps between `=` rules and
# with a clock time after the seconds.
SUMMARY_RE = re.compile(r"^=*\s*(\d+ \w+(?:, \d+ \w+)*) in \d+(?:\.\d+)?s\b[^=]*=*\s*$")
FAILED_RE = re.compile(r"^FAILED (.+?)(?: - .*)?$")


def _tail(text: str, attempt: int) -> list[str] | None:
    """Attempt `attempt`'s output tail, unindented, or None when the record has no such attempt."""
    found, in_tail, lines = False, False, []
    for line in text.splitlines():
        if m := ATTEMPT_RE.match(line):
            if found:
                break
            found, in_tail = int(m.group(1)) == attempt, False
        elif found and TAIL_RE.match(line):
            in_tail = True
        elif found and in_tail and line.startswith("    "):
            lines.append(line[4:])
    return lines if found else None


def named(path: str | None, attempt: str | None) -> tuple[list[str] | None, str]:
    """The ids attempt `attempt` of the record at `path` names, in order, or None; and why."""
    if not path:
        return None, f"no {GATE_ENV} names a red gate record"
    if not attempt or not attempt.isdigit():
        return None, f"no {ATTEMPT_ENV} names an attempt"
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            text = f.read()
    except OSError as e:
        return None, f"couldn't read {path}: {e}"
    tail = _tail(text, int(attempt))
    if tail is None:
        return None, f"{path} has no attempt {attempt}"
    counts = None
    for line in tail:
        if m := SUMMARY_RE.match(line.strip()):
            pairs = (part.split(" ") for part in m.group(1).split(", "))
            counts = {word: int(n) for n, word in pairs}
    if counts is None or "failed" not in counts:
        return None, f"attempt {attempt}'s tail has no pytest summary with a failed count"
    if "error" in counts or "errors" in counts:
        return None, f"attempt {attempt}'s pytest summary names an error"
    ids = list(dict.fromkeys(m.group(1).strip() for x in tail if (m := FAILED_RE.match(x))))
    n, said = counts["failed"], f"{len(ids)} test id{'' if len(ids) == 1 else 's'}"
    if len(ids) != n:
        return None, f"attempt {attempt}'s tail names {said} for {n} failed"
    return ids, f"the {said} attempt {attempt} of the red gate names"


def main() -> int:
    """One line on stderr saying which runs and why; 0 to run pytest on the ids alone, else 1."""
    ids, why = named(os.environ.get(GATE_ENV), os.environ.get(ATTEMPT_ENV))
    if ids is None:
        print(f"check.sh --failed: running the whole check: {why}", file=sys.stderr)
        return 1
    print(f"check.sh --failed: running pytest alone, on {why}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
