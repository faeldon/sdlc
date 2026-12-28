"""565: this repo's gates, run on GitHub Actions on the private gate mirror, off this machine.

`run` has three modes, each one of this repo's remote gates, each falling back to a gate here:

- `run`, the round gate: `./check.sh --round --remote`, `[commands] round_remote` (567), whose
  75 the factory answers with `round_check`, `./check.sh --round`;
- `run --full`, a landing's whole gate: `./check.sh --remote`, `[commands] land_remote` (572),
  the whole of pytest across the shards, nothing left out whatever `SDLC_CHANGED` holds; its 75
  falls back to `check`, `./check.sh`;
- `run --failed`, a bisected prefix's: `./check.sh --failed --remote`, `[commands]
  bisect_remote` (572), which reads the failed ids here, from the red record `SDLC_RED_GATE` and
  `SDLC_RED_ATTEMPT` name (`failed_gate.named()`), and sends them in the scratch commit's message
  alone, one `Failed: <id>` line each; with none named it exits 75, pushing nothing, and its 75
  falls back to `bisect_check`, `./check.sh --failed`.

Its exit, which `check.sh` hands on:

- 0, the remote gate passed: `check.sh` runs the two `claude plugin validate` steps alone;
- 1, the remote gate was red: `check.sh` exits non-zero and runs nothing else;
- 75 (`EX_TEMPFAIL`), the remote couldn't run: `check.sh` exits 75 and runs nothing else, handing
  the gate back to its caller, the line it prints naming the gate to run here: the factory then
  runs the local command on a gate's share, and a person runs that by hand;
- 2, usage.

The factory's gate record names the remote that decided an attempt on its `Remote: <key>` line
(`round_remote`, `land_remote` or `bisect_remote`), and none where the local command did: a
fallback's says why the remote couldn't run instead, on its `Fallback: <why>` line (600).

After a verdict of 0 or 1 it prints `SDLC-REMOTE-CHECK: <seconds>` once, before the verdict's own
lines (`check_seconds()`): the longest job's span over its gate steps, which only the run's jobs
know. The factory subtracts it from the remote's whole time to learn its overhead, and runs each
remote first only when it pays: a step whose own past runs here in under twice that overhead runs
here instead (575). Never on 75, nor when a step's time is missing.

`run` builds a throwaway commit of the worktree as it stands (a temp index outside the tree, `git
add -A`, `write-tree`, `commit-tree`: no branch, index or `HEAD` moves), pushes it to the mirror
the clone's `git config gate.mirror` names, only once GitHub says that repo is private, since the
commit carries the change's uncommitted folder, under `refs/gates/<login>/` alone, dispatches
`.github/workflows/gate.yml` on the mirror's `main`, polls the run, prints what a red run found,
cancels a run still going and deletes the ref. Anything short of a run that reached its gate steps
is 75, so an infrastructure fault never reads as a red build; so is a run whose gate step was
cancelled rather than failed, by a job's `timeout-minutes` or otherwise, even mid-pytest, and one
whose setup step timed out, as `gate.yml`'s playwright install does past its own 4 minutes. The
line a 75 prints, "The remote gate couldn't run: <why>. The gate to run here: <command>.", is
where the factory reads the `Fallback: <why>` line of its gate record (600). Nothing it prints
names the mirror: the gate record's tail is committed with the change, which reaches the public
repo at close. Every `gh` call goes to github.com, the host the push always reaches: `--hostname
github.com` on each `gh api`, and `GH_HOST=github.com` over the caller's for the `--repo` calls.

`shard <i> <n>` is the runner's side, which `gate.yml` calls: pytest, told `--round`, on shard
`i`'s test files, with `SDLC_CHANGED` set from the dispatch's `changed` and `changed_set` inputs
(the `CHANGED` and `CHANGED_SET` variables) or left unset, so `round_gate.left_out()` leaves out
what it would here: nothing, for `--full` and `--failed`, which dispatch it unset. A scratch
commit whose message holds `Failed:` lines runs pytest told `--failed` in `--round`'s place, the
ids in `SDLC_FAILED_IDS` (`failed_gate.IDS_ENV`), which `conftest.py` reads as it reads the red
record here. `gate.yml` is the same for every mode.

The shards split by measured time (576). Each shard prints a `TIME_TAG` line per file it ran with
its tests' seconds; after a run that reached its tests, `run` reads them from `gh run view --log`
into `TIMES_FILE` in the git common dir, and the next scratch commit carries that file at
`TIMES_PATH`, added to the temp index alone, which `split()` reads. With no times kept, the commit
and the split are as before 576. Measuring never changes an exit and prints nothing.

657: in round mode, when `impact_gate.ruling()` lets the impact map (`impact-map.json` in the git
common dir, rebuilt by hand: `uv run --group dev --with coverage python tests/impact_map.py
build`) narrow the round here, the scratch commit carries the map and the round's full changed
paths in one file at `IMPACT_PATH`, added to the temp index alone as the times are
(`carry_impact()`). The runner names it in `SDLC_IMPACT_MAP`, with the full paths in
`SDLC_CHANGED` (`carried()`), so its `pytest --round` narrows as the local one does; `split()`
weighs each file by the share of its tests' seconds the map keeps, and `shard()` prints no time
for a file the map cut any test of. A carry that fails leaves the runner unnarrowed; `--full` and
`--failed` never carry it, and `gate.yml` needs no input for it.

653: the files in `BROWSER_FILES` ride shard `BROWSER_SHARD` whatever their weight, the one shard
`gate.yml` installs Chromium on, and every shard's pytest runs with `SDLC_BROWSER=required`, under
which a browser test that can't start Chromium fails rather than skips.

602: `run`, in every mode, first forecasts the mirror's Actions budget, and when it runs out within
`WARN_DAYS` and before the month resets, or is spent, prints one of two fixed `WARN_LINE` lines
first, before the push, its figures alone changing (`forecast()`): the factory keeps the line as a
note `status` shows. The figures come from the mirror owner's budgets and month's usage, two `gh
api` GETs made at most once a day, and once more while that reading warns, so a warning is the
newer read's (655), cached in `BILLING_FILE` in the git common dir, a failed read cached as one
(`billing()`), and from each finished run's billed job minutes, which `poll()` logs in
`BILLED_FILE` beside it, whatever its verdict. A read that fails, a token without
`admin:org`, or a forecast that raises prints nothing and changes nothing. `budget [--fresh]`
prints the figures for the person, `--fresh` reading again. Nothing here ever changes a budget.

docs/CONTRIBUTING.md, *The round gate off this machine*, says how to set it up.
"""

from __future__ import annotations

import datetime as dt
import json
import math
import os
import re
import secrets
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import tomllib
from collections.abc import Callable
from pathlib import Path
from xml.etree import ElementTree

import failed_gate
import impact_gate
import round_gate

PASSED, RED, USAGE, FALLBACK = 0, 1, 2, 75
# Seconds between two calls that read the run, the time a dispatched run has to start a job, the
# whole remote attempt from the push to the verdict, and the age past which a ref of one's own
# login is an orphan to sweep. `BUDGET` plus the validates after a pass fits inside the factory's
# `GATE_TIMEOUT`; a fallback's local round gate is a run of its own, with a whole one (567,
# test_remote_gate.py).
POLL = 30
START_WAIT = 5 * 60
BUDGET = 15 * 60
STALE = 2 * 60 * 60
# A git or gh call that hangs is a fault of the remote's, never a red build.
CALL_TIMEOUT = 120
KEY = "gate.mirror"
WORKFLOW = ".github/workflows/gate.yml"
UPDATE_STEP = "docs/CONTRIBUTING.md, *The round gate off this machine*"
# The steps of `gate.yml` whose failure is a red build; any other step failing is the remote's.
GATE_STEPS = ("ruff check", "ruff format --check", "pytest")
SUMMARY_MAX = 60
# What a finished run prints of its check's own seconds (575 R7), which the factory subtracts from
# the remote's whole time to learn its overhead.
CHECK_LINE = "SDLC-REMOTE-CHECK:"
MIRROR_SHAPE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+$")
LOGIN_SHAPE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]*$")
STAMP = "%Y%m%dT%H%M%SZ"
# What `gh run view --log-failed` puts before each line, and what the runner's colours add.
LOG_STAMP = re.compile(r"^\ufeff?\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z ?")
ANSI = re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]")
SUMMARY_LINE = re.compile(r"^(?:FAILED |ERROR |ERROR: |Would reformat: |\S+:\d+:\d+: [A-Z]+\d+ )")
ZERO = "0" * 40
# Where every `gh` call goes, whatever host the caller's `gh` defaults to (567 R14).
GH_HOST = "github.com"
# What the round gate is called here, named when the remote couldn't run (567 R12); and, by mode,
# the gate each mode hands back (572 R11): a landing's full gate and a bisect's.
LOCAL_GATE = "./check.sh --round"
FULL_GATE = "./check.sh"
FAILED_GATE = "./check.sh --failed"
LOCAL_GATES = {"round": LOCAL_GATE, "full": FULL_GATE, "failed": FAILED_GATE}
# The scratch commit's lines naming a bisect's ids, one each after its `gate <id>` subject, which
# the runner reads from its checkout's `HEAD` (572 R11, R12).
FAILED_LINE = re.compile(r"^Failed: (.+?)\s*$", re.M)
IDS_ENV = failed_gate.IDS_ENV

# 653: the files holding `pytest.mark.browser` ride the one shard `gate.yml` installs Chromium on,
# where `BROWSER_ENV` makes a missing browser fail them rather than skip them.
BROWSER_FILES = ("tests/test_board_browser.py",)
BROWSER_SHARD = 1
BROWSER_ENV = "SDLC_BROWSER"

# 576: where the scratch commit carries the measured times, which the runner splits by; the file
# in the git common dir that keeps them here; and the tag of a shard's line giving one file's.
TIMES_PATH = "tests/remote_gate_times.json"
TIMES_FILE = "remote-gate-times.json"
TIME_TAG = "remote-gate-time"
TIME_LINE = re.compile(rf"^{TIME_TAG} (\d+(?:\.\d+)?) (\S+\.py)$")

# 657: where a round's scratch commit carries the impact map and the round's full changed paths,
# in one file so they can't travel apart, which the runner narrows by as the local round does.
IMPACT_PATH = "tests/remote_gate_impact.json"

# 602: the forecast of the gate mirror's Actions budget. A warning when it runs out within
# `WARN_DAYS` and before the month resets; `PRICE`, the dollars a billed minute of the Linux
# standard runner `gate.yml` runs on; the billing read's cache and the gates' own billed-minutes
# log, both in the git common dir, the log's rows kept `BILLED_KEEP` days; a cache under
# `BILLING_FRESH` seconds old makes no call; each billing call's timeout.
WARN_DAYS = 3
PRICE = 0.006
BILLING_FILE = "remote-gate-billing.json"
BILLED_FILE = "remote-gate-billed.jsonl"
BILLED_KEEP = 40
BILLING_FRESH = 24 * 60 * 60
BILLING_TIMEOUT = 10
WARN_LINE = "SDLC-REMOTE-WARN:"
# The warning's two fixed lines: only their figures change (R3).
WARN_SOON = (
    f"{WARN_LINE} the gate mirror's Actions budget runs out in about {{days}} days, on {{date}}, "
    "before the month resets on {reset}: raising it by ${amount} would carry it there"
)
WARN_SPENT = (
    f"{WARN_LINE} the gate mirror's Actions budget is spent, so remote gates fall back here "
    "until {reset}: raising it by ${amount} would carry it there"
)
WARN_SHAPE = re.compile(
    r"^SDLC-REMOTE-WARN: the gate mirror's Actions budget (?:runs out in about \d+\.\d days, on "
    r"\d{4}-\d{2}-\d{2}, before the month resets on \d{4}-\d{2}-\d{2}|is spent, so remote gates "
    r"fall back here until \d{4}-\d{2}-\d{2}): raising it by \$\d+ would carry it there$"
)

# Stood in by the tests.
clock: Callable[[], float] = time.monotonic
sleep: Callable[[float], None] = time.sleep


def now() -> dt.datetime:
    """The wall clock, in UTC: a ref's stamp and the sweep's age."""
    return dt.datetime.now(dt.UTC)


class Fallback(Exception):
    """The remote couldn't run, and why: `run` exits 75, handing the round gate back."""


class Interrupted(Exception):
    """A caught signal: `run` cleans up and exits 128 plus its number."""

    def __init__(self, signum: int) -> None:
        super().__init__(signum)
        self.signum = signum


def mirror_of(value: str) -> str | None:
    """`value`, stripped, when it is `<owner>/<name>`; None for anything else, unset included."""
    value = value.strip()
    return value if MIRROR_SHAPE.match(value) else None


def redactor(mirror: str) -> Callable[[str], str]:
    """A function that replaces every mention of `mirror` in a text: its URLs, `<owner>/<name>`,
    and `<name>/<name>`, the tail of the runner's checkout path (`.../work/<name>/<name>`)."""
    name = mirror.split("/", 1)[1]
    found = re.compile(
        "|".join(
            re.escape(p)
            for p in (
                f"https://github.com/{mirror}.git",
                f"https://github.com/{mirror}",
                f"git@github.com:{mirror}.git",
                f"git@github.com:{mirror}",
                f"{name}/{name}",
                mirror,
            )
        ),
        re.IGNORECASE,
    )
    checkout = f"{name}/{name}".lower()
    return lambda text: found.sub(
        lambda m: "<checkout>" if m.group(0).lower() == checkout else "the gate mirror", text
    )


def triggers() -> set[str]:
    """Every path that brings a left-out file's tests back."""
    return {path for paths in round_gate.TRIGGERS.values() for path in paths}


def reduced_changed(changed: str | None) -> tuple[str, str]:
    """The dispatch's `changed` and `changed_set` inputs for `SDLC_CHANGED` as `changed` holds
    it: only its lines that are a trigger, each once, since `left_out()` reads no other and reads
    them as a set; and `false` when it is unset, which leaves nothing out, unlike an empty one."""
    if changed is None:
        return "", "false"
    keep = triggers()
    return "\n".join(dict.fromkeys(line for line in changed.splitlines() if line in keep)), "true"


def runner_changed(changed: str, changed_set: str) -> str | None:
    """`SDLC_CHANGED` on the runner, from the two inputs: None leaves it unset."""
    return changed if changed_set == "true" else None


def suite_files(root: Path) -> list[tuple[str, int]]:
    """Every file pytest's default `python_files` patterns match under the `testpaths` of
    `root`'s `pyproject.toml`, by its repo path, with its size, sorted; a folder pytest never
    enters (a dot folder, `__pycache__`) is skipped."""
    config = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    paths = config.get("tool", {}).get("pytest", {}).get("ini_options", {}).get("testpaths", ["."])
    found: dict[str, int] = {}
    for top in paths:
        for pattern in ("test_*.py", "*_test.py"):
            for path in (root / top).rglob(pattern):
                rel = path.relative_to(root)
                if any(p.startswith(".") or p == "__pycache__" for p in rel.parts[:-1]):
                    continue
                found[rel.as_posix()] = path.stat().st_size
    return sorted(found.items())


def split(
    files: list[tuple[str, int]],
    n: int,
    light: set[str],
    times: dict[str, float] | None = None,
    shares: dict[str, float] | None = None,
) -> list[list[str]]:
    """`files` in `n` shards, greedy by weight, largest first, each to the lightest shard so far
    (the lowest-numbered on a tie), a file in `light` weighing nothing; each shard sorted. A file
    `times` measured weighs its seconds, and one it didn't its size at the measured files'
    seconds per byte (576); with no measured file among `files`, each weighs its size, as
    before. A file in `shares` weighs that share of it, the share of its map-held tests' seconds
    the round's map keeps (`impact_gate.shares()`, 657): nothing when it cut them all. A
    `BROWSER_FILES` file is seated on shard `BROWSER_SHARD` first, its weight counted there, and
    the rest dealt around it (653)."""
    measured = [(path, size) for path, size in files if path in (times or {})]
    total = sum(size for _, size in measured)
    if times and measured and total:
        rate = sum(times[path] for path, _ in measured) / total
        weigh: dict[str, float] = {p: times[p] if p in times else s * rate for p, s in files}
    else:
        weigh = dict(files)
    share = shares or {}
    weight = {path: 0 if path in light else weigh[path] * share.get(path, 1.0) for path, _ in files}
    shards: list[list[str]] = [[] for _ in range(n)]
    loads = [0] * n
    for path in BROWSER_FILES:
        if path in weight:
            shards[BROWSER_SHARD - 1].append(path)
            loads[BROWSER_SHARD - 1] += weight.pop(path)
    for path in sorted(weight, key=lambda p: (-weight[p], p)):
        at = min(range(n), key=lambda i: (loads[i], i))
        shards[at].append(path)
        loads[at] += weight[path]
    return [sorted(shard) for shard in shards]


PYTEST = ["-m", "pytest", "-q", "-n", "auto", "--dist", "worksteal", "--round"]


def failed_ids(message: str) -> list[str]:
    """The ids a scratch commit's `message` names, one `Failed: <id>` line each, in order."""
    return FAILED_LINE.findall(message)


def pytest_args(ids: list[str]) -> list[str]:
    """pytest's arguments on a runner: told `--round`, or, for a bisect's `ids`, `--failed` in
    its place (572 R12)."""
    return PYTEST if not ids else [*PYTEST[:-1], "--failed"]


def read_times(path: Path) -> dict[str, float]:
    """The `{file: seconds}` map in the JSON file at `path`; empty when it is missing, unreadable
    or holds anything else."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    if not isinstance(data, dict):
        return {}
    return {
        str(k): float(v)
        for k, v in data.items()
        if isinstance(v, int | float) and not isinstance(v, bool) and v >= 0
    }


def _changed_of(env: dict[str, str]) -> str | None:
    return runner_changed(env.get("CHANGED", ""), env.get("CHANGED_SET", "false"))


def carried(root: Path, env: dict[str, str]) -> tuple[dict, list[str]] | None:
    """The map and full changed paths the scratch commit carries at `IMPACT_PATH`, when the
    round gave `SDLC_CHANGED` and `impact_gate.usable()` lets the map narrow by them, the
    ancestry check the helper's (657 R11); else None, and the runner narrows by nothing."""
    path = root / IMPACT_PATH
    if _changed_of(env) is None or not path.is_file():
        return None
    try:
        changed = json.loads(path.read_text(encoding="utf-8"))["changed"]
    except (OSError, ValueError, KeyError, TypeError):
        return None
    if not isinstance(changed, list) or not all(isinstance(p, str) for p in changed):
        return None
    m = impact_gate.load(path)
    if impact_gate.usable(m, changed, None, root, impact_gate.now(), named=True):
        return None
    return m, changed


def shard_command(
    i: int, n: int, root: Path, env: dict[str, str], ids: list[str] | None = None
) -> tuple[list[str], dict]:
    """Shard `i` of `n`'s test files in `root`, split by the times the scratch commit carries at
    `TIMES_PATH` (576), and the environment its pytest runs under: `SDLC_BROWSER=required`, so a
    browser test with no Chromium fails rather than skips (653); `SDLC_CHANGED` from `CHANGED`
    and `CHANGED_SET`, or unset; and with a bisect's `ids`, `SDLC_FAILED_IDS` holding them, one a
    line (572 R12). When the commit carries a map the round may narrow by (`carried()`, 657),
    `SDLC_IMPACT_MAP` names it and `SDLC_CHANGED` holds its full paths, and the split weighs each
    file by what the map keeps of it; otherwise `SDLC_IMPACT_MAP` is empty, no map."""
    changed = _changed_of(env)
    run_env = {k: v for k, v in env.items() if k not in ("SDLC_CHANGED", IDS_ENV)}
    run_env[BROWSER_ENV] = "required"
    run_env[impact_gate.MAP_ENV] = ""
    if changed is not None:
        run_env["SDLC_CHANGED"] = changed
    if ids:
        run_env[IDS_ENV] = "\n".join(ids)
    shares = None
    if not ids and (impact := carried(root, env)) is not None:
        m, paths = impact
        run_env[impact_gate.MAP_ENV] = str(root / IMPACT_PATH)
        run_env["SDLC_CHANGED"] = "\n".join(paths)
        shares = impact_gate.shares(m, paths)
    light = set(round_gate.left_out(changed))
    times = read_times(root / TIMES_PATH)
    return split(suite_files(root), n, light, times, shares)[i - 1], run_env


def junit_times(path: Path) -> dict[str, float]:
    """Each file's summed `<testcase time>` in pytest's xunit1 junit XML at `path`, by the
    `file` attribute; empty when it can't be read."""
    try:
        tree = ElementTree.parse(path)
    except (OSError, ElementTree.ParseError):
        return {}
    found: dict[str, float] = {}
    for case in tree.iter("testcase"):
        try:
            seconds = float(case.get("time", ""))
        except ValueError:
            continue
        if case.get("file"):
            found[case.get("file")] = found.get(case.get("file"), 0.0) + seconds
    return found


def head_message(root: Path) -> str:
    """The message of `root`'s `HEAD`, the scratch commit `actions/checkout` checked out; empty
    when git can't say."""
    done = subprocess.run(
        ["git", "log", "-1", "--format=%B"], cwd=root, capture_output=True, text=True,
        encoding="utf-8", errors="replace",
    )  # fmt: skip
    return done.stdout if not done.returncode else ""


def shard(i: int, n: int, root: Path, env: dict[str, str]) -> int:
    """Run shard `i` of `n`, pytest's exit its own; a shard with no files passes, never running
    the whole suite in their place. A scratch commit naming `Failed:` ids runs them alone, as
    `--failed` does here: a shard holding none of them exits 5, which `--failed` reads as a
    pass. After pytest, one `TIME_TAG` line for each file it ran with its tests' seconds, but a
    file the round left out, whose time here is its fast tests' alone (576), and a file the map
    cut any test of (657 R12)."""
    ids = failed_ids(head_message(root))
    files, run_env = shard_command(i, n, root, env, ids)
    if not files:
        print(f"shard {i} of {n} has no test files", flush=True)
        return PASSED
    light = set(round_gate.left_out(_changed_of(env)))
    if not ids and (impact := carried(root, env)) is not None:
        light |= {impact_gate.file_of(t) for t in impact_gate.cut(*impact)}
    with tempfile.TemporaryDirectory(prefix="remote-gate-") as folder:
        junit = Path(folder) / "junit.xml"
        argv = [sys.executable, *pytest_args(ids), f"--junitxml={junit}",
                "-o", "junit_family=xunit1", *files]  # fmt: skip
        code = subprocess.run(argv, cwd=root, env=run_env).returncode
        times = junit_times(junit)
    for path in sorted(times):
        if path in files and path not in light:
            print(f"{TIME_TAG} {times[path]:.3f} {path}", flush=True)
    return code


def started(run: dict) -> bool:
    """Whether any job of `run` has left the queue."""
    return any(job.get("status") not in ("queued", "waiting", "pending", "requested")
               for job in run.get("jobs") or [])  # fmt: skip


def verdict(run: dict) -> tuple[int, str] | None:
    """What a run, as `gh run view --json status,conclusion,jobs` gives it, says: None while it
    goes; 1 when a gate step failed; 0 when every job and every step succeeded, each job with its
    `pytest` step; 75 with why in every other case."""
    if run.get("status") != "completed":
        return None
    jobs = run.get("jobs") or []
    red = [
        f"{job.get('name')}: {step.get('name')}"
        for job in jobs
        for step in job.get("steps") or []
        if step.get("name") in GATE_STEPS and step.get("conclusion") == "failure"
    ]
    if red:
        return RED, "red at " + ", ".join(red)
    conclusion = run.get("conclusion")
    if conclusion == "startup_failure":
        return FALLBACK, "the run failed to start"
    if conclusion == "cancelled":
        return FALLBACK, "the run was cancelled"
    if not jobs:
        return FALLBACK, "the run had no jobs"
    for job in jobs:
        steps = job.get("steps") or []
        if not steps:
            return FALLBACK, f"{job.get('name')} ran no steps (the minutes may have run out)"
        for step in steps:
            if step.get("conclusion") != "success":
                return FALLBACK, f"{job.get('name')}: {step.get('name')} {step.get('conclusion')}"
        if job.get("conclusion") != "success":
            return FALLBACK, f"{job.get('name')} {job.get('conclusion')}"
        if not any(step.get("name") == "pytest" for step in steps):
            return FALLBACK, f"{job.get('name')} ran no pytest step"
    if conclusion != "success":
        return FALLBACK, f"the run concluded {conclusion}"
    return PASSED, "every job and step passed"


def check_seconds(run: dict) -> float | None:
    """The seconds a finished run's check took on its runners, which only the remote knows (575
    R7): the longest job's span from its first gate step's (`GATE_STEPS`) `startedAt` to its last
    gate step's `completedAt`, to one decimal; None when a job has no gate step, or one of those
    times is missing or won't parse, and for any malformed `jobs` entry (588): a job or a step
    that isn't a dict, steps that aren't a list, or an aware time beside a naive one. It is read
    after the run's verdict, so it never raises."""
    spans = []
    try:
        for job in run.get("jobs") or []:
            listed = job.get("steps") or [] if isinstance(job, dict) else None
            if not isinstance(listed, list) or not all(isinstance(s, dict) for s in listed):
                return None
            steps = [s for s in listed if s.get("name") in GATE_STEPS]
            if not steps:
                return None
            start = dt.datetime.fromisoformat(steps[0]["startedAt"])
            end = dt.datetime.fromisoformat(steps[-1]["completedAt"])
            spans.append((end - start).total_seconds())
    except (KeyError, TypeError, ValueError):
        return None
    return round(max(spans), 1) if spans and max(spans) >= 0 else None


def billed_minutes(run: dict) -> int:
    """The minutes a finished run is billed (602 R4): the sum, over its jobs with both `startedAt`
    and `completedAt`, of each job's span rounded up to a whole minute. Raises on a malformed
    `jobs`, which its caller drops."""
    total = 0
    for job in run.get("jobs") or []:
        if not (job.get("startedAt") and job.get("completedAt")):
            continue
        span = dt.datetime.fromisoformat(job["completedAt"]) - dt.datetime.fromisoformat(
            job["startedAt"]
        )
        total += max(0, math.ceil(span.total_seconds() / 60))
    return total


def failure_lines(log: str) -> list[str]:
    """The lines of the gate steps in `gh run view --log-failed`'s `log`, each `<job>\\t<step>\\t
    <timestamp> <line>`, as the step printed them: the prefixes and colours gone. `UNKNOWN STEP`,
    which gh prints when it can't place a line, is kept."""
    lines = []
    for raw in log.splitlines():
        parts = raw.split("\t", 2)
        if len(parts) < 3 or parts[1] not in (*GATE_STEPS, "UNKNOWN STEP"):
            continue
        lines.append(ANSI.sub("", LOG_STAMP.sub("", parts[2])).rstrip())
    return lines


def log_times(log: str) -> dict[str, float]:
    """The `{file: seconds}` the shards' `TIME_TAG` lines in `gh run view --log`'s `log` give,
    read from the `pytest` step's lines (or `UNKNOWN STEP`'s, when gh can't place them), each a
    file's last (576)."""
    found: dict[str, float] = {}
    for raw in log.splitlines():
        parts = raw.split("\t", 2)
        if len(parts) < 3 or parts[1] not in ("pytest", "UNKNOWN STEP"):
            continue
        matched = TIME_LINE.match(ANSI.sub("", LOG_STAMP.sub("", parts[2])).strip())
        if matched:
            found[matched.group(2)] = float(matched.group(1))
    return found


def summary(lines: list[str]) -> list[str]:
    """At most `SUMMARY_MAX` lines naming what failed: pytest's `FAILED` and `ERROR` lines, ruff's
    findings and `Would reformat:` lines, each once, in order."""
    found = list(dict.fromkeys(line for line in lines if SUMMARY_LINE.match(line)))
    if len(found) > SUMMARY_MAX - 1:
        found = [*found[: SUMMARY_MAX - 2], f"... and {len(found) - (SUMMARY_MAX - 2)} more"]
    return [failed_gate.REMOTE_FAILURES, *found]


def gate_id() -> str:
    """A fresh gate's id: its UTC stamp, which the sweep reads, and 8 hex."""
    return f"{now().strftime(STAMP)}-{secrets.token_hex(4)}"


def stale(tail: str, at: dt.datetime) -> bool:
    """Whether a ref named `tail` under one's own `refs/gates/<login>/` is older than `STALE` at
    `at`; one whose stamp can't be read is never taken for stale."""
    try:
        stamp = dt.datetime.strptime(tail[:16], STAMP).replace(tzinfo=dt.UTC)
    except ValueError:
        return False
    return (at - stamp).total_seconds() > STALE


def month_reset(at: dt.datetime) -> dt.datetime:
    """When the month `at` falls in resets: 00:00 UTC on the first of the next month."""
    first = at.astimezone(dt.UTC).replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    return (first + dt.timedelta(days=32)).replace(day=1)


def _row_at(row: object) -> dt.datetime | None:
    """A billed-minutes row's `at`, aware, or None when it won't read."""
    try:
        at = dt.datetime.fromisoformat(row["at"])  # type: ignore[index]
    except (KeyError, TypeError, ValueError):
        return None
    return at if at.tzinfo is not None else None


def _row_minutes(row: object) -> int:
    minutes = row.get("minutes") if isinstance(row, dict) else None
    ok = isinstance(minutes, int) and not isinstance(minutes, bool) and minutes >= 0
    return minutes if ok else 0


def billed_rows(path: Path) -> list[dict]:
    """The billed-minutes rows in the JSON-lines file at `path` whose `at` reads; none when it is
    missing or unreadable."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return []
    rows = []
    for line in text.splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if isinstance(row, dict) and _row_at(row) is not None:
            rows.append({"at": row["at"], "minutes": _row_minutes(row)})
    return rows


def write_billed(path: Path, rows: list[dict], at: dt.datetime) -> None:
    """Write `rows` to `path` whole, through a temp file beside it, less those older than
    `BILLED_KEEP` days at `at`; raises what the write raises, the temp file removed."""
    keep = at - dt.timedelta(days=BILLED_KEEP)
    text = "".join(json.dumps(r) + "\n" for r in rows if (_row_at(r) or keep) > keep)
    temp = path.with_name(f"{BILLED_FILE}.{os.getpid()}.tmp")
    try:
        temp.write_text(text, encoding="utf-8", newline="\n")
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def figures(billing: dict, rows: list[dict], at: dt.datetime) -> dict:
    """The forecast's figures (602 R2) at `at` from `billing` (`{budget, net, through,
    day_gross}`) and the gates' own billed-minutes `rows`: `left`, the budget less the month's net
    and `PRICE` times the own minutes since the report's newest day began (the month's start when
    it has none); `rate`, the larger of `PRICE` times the own minutes of the last 24 hours and the
    report's newest complete day's gross; `days` left at that rate (None burning nothing, 0
    spent); `runs_out` and `reset` as ISO dates (`runs_out` None burning nothing); and `raise`,
    the rate times the days to the reset less what's left, rounded up to whole dollars. Pure."""
    reset = month_reset(at)
    through = billing.get("through")
    if through:
        since = dt.datetime.combine(dt.date.fromisoformat(through), dt.time(), dt.UTC)
    else:
        since = at.astimezone(dt.UTC).replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    day_ago = at - dt.timedelta(days=1)
    own_since = own_day = 0
    for row in rows:
        when = _row_at(row)
        if when is None or when > at:
            continue
        minutes = _row_minutes(row)
        own_since += minutes if when >= since else 0
        own_day += minutes if when > day_ago else 0
    left = round(billing["budget"] - billing["net"] - PRICE * own_since, 6)
    rate = round(max(PRICE * own_day, billing["day_gross"]), 6)
    to_reset = (reset - at).total_seconds() / 86400
    days = 0.0 if left <= 0 else left / rate if rate > 0 else None
    runs_out = (at + dt.timedelta(days=days)).date().isoformat() if days is not None else None
    return {
        "left": left, "rate": rate, "days": days, "runs_out": runs_out,
        "reset": reset.date().isoformat(), "to_reset": to_reset,
        "raise": math.ceil(round(rate * to_reset - left, 2)),
    }  # fmt: skip


def forecast(billing: dict | None, rows: list[dict], at: dt.datetime) -> str | None:
    """The warning at `at`, or None (602 R1-R3): None with no `billing`, a rate of 0 with the
    budget not spent, or a run-out more than `WARN_DAYS` off or at or past the month's reset;
    else one of the two fixed lines, its figures from `figures()` alone, so nothing a reply said
    reaches it. Pure."""
    if billing is None:
        return None
    got = figures(billing, rows, at)
    if got["left"] <= 0:
        return WARN_SPENT.format(reset=got["reset"], amount=max(1, got["raise"]))
    if got["days"] is None or got["days"] > WARN_DAYS:
        return None
    if at + dt.timedelta(days=got["days"]) >= month_reset(at):
        return None
    return WARN_SOON.format(days=f"{got['days']:.1f}", date=got["runs_out"], reset=got["reset"],
                            amount=got["raise"])  # fmt: skip


def _amount(value: object) -> float:
    """A reply's amount as a float; raises `ValueError` on anything but an int or a float."""
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise ValueError(f"not an amount: {value!r}")
    return float(value)


def budget_of(reply: object) -> float | None:
    """The smallest organization-scoped Actions budget whose `prevent_further_usage` is on in the
    budgets `reply` (602 R8), its product named as `budget_product_sku` or `budget_product_skus`,
    in any case; None with none. Raises `ValueError` on a reply, or an entry, it can't place."""
    budgets = reply.get("budgets") if isinstance(reply, dict) else None
    if not isinstance(budgets, list):
        raise ValueError("no budgets list")
    found = []
    for entry in budgets:
        if not isinstance(entry, dict):
            raise ValueError("a budget isn't an object")
        named = entry.get("budget_product_skus", entry.get("budget_product_sku"))
        named = [named] if isinstance(named, str) else named
        if not isinstance(named, list) or not all(isinstance(n, str) for n in named):
            raise ValueError("a budget's product can't be read")
        if "actions" not in (n.lower() for n in named):
            continue
        if str(entry.get("budget_scope")).lower() != "organization":
            continue
        if entry.get("prevent_further_usage") is True:
            found.append(_amount(entry.get("budget_amount")))
    return min(found) if found else None


def usage_of(reply: object) -> tuple[float, str | None, float]:
    """From the month's usage `reply` (602 R8): the sum of its Actions items' `netAmount`; its
    newest day, as an ISO date (None with no Actions item); and the Actions gross of the newest
    day before that (0 with none). `product` is read in any case, other products skipped. Raises
    `ValueError` on a reply, or an item, it can't place."""
    items = reply.get("usageItems") if isinstance(reply, dict) else None
    if not isinstance(items, list):
        raise ValueError("no usageItems list")
    net, gross = 0.0, {}
    for item in items:
        if not isinstance(item, dict) or not isinstance(item.get("product"), str):
            raise ValueError("a usage item can't be placed")
        if item["product"].lower() != "actions":
            continue
        day = dt.date.fromisoformat(str(item.get("date"))[:10]).isoformat()
        net += _amount(item.get("netAmount"))
        gross[day] = gross.get(day, 0.0) + _amount(item.get("grossAmount"))
    through = max(gross) if gross else None
    before = [day for day in gross if day != through]
    return round(net, 6), through, round(gross[max(before)], 6) if before else 0.0


def parse_billing(budgets: object, usage: object) -> dict | None:
    """`{budget, net, through, day_gross}` from the two replies, or None when either can't be read
    or no Actions budget stops usage. Pure."""
    try:
        budget = budget_of(budgets)
        if budget is None:
            return None
        net, through, day_gross = usage_of(usage)
    except (ValueError, TypeError):
        return None
    return {"budget": budget, "net": net, "through": through, "day_gross": day_gross}


def _gh_env(env: dict[str, str]) -> dict[str, str]:
    return {**env, "GH_PROMPT_DISABLED": "1", "GH_HOST": GH_HOST}


def read_billing(owner: str, env: dict[str, str], at: dt.datetime) -> dict | None:
    """`owner`'s budgets and its usage for `at`'s UTC year and month, read with two `gh api` GETs
    to github.com, each within `BILLING_TIMEOUT`, as `parse_billing()` gives them; None when a
    call fails, times out or replies with what won't read (602 R5-R7)."""
    paths = (
        f"organizations/{owner}/settings/billing/budgets",
        f"organizations/{owner}/settings/billing/usage?year={at.year}&month={at.month}",
    )
    replies = []
    for path in paths:
        try:
            done = subprocess.run(
                ["gh", "api", path, "--hostname", GH_HOST], env=_gh_env(env), capture_output=True,
                text=True, encoding="utf-8", errors="replace", timeout=BILLING_TIMEOUT,
            )  # fmt: skip
            if done.returncode:
                return None
            replies.append(json.loads(done.stdout))
        except (OSError, ValueError, subprocess.TimeoutExpired):
            return None
    return parse_billing(*replies)


def _cached(path: Path, owner: str, at: dt.datetime) -> tuple[bool, dict | None, bool]:
    """Whether the cache at `path` holds a read of `owner`'s billing in `at`'s month under
    `BILLING_FRESH` seconds old, what it holds (figures, or None for a failed read), and whether
    that read was a recheck of a warning (655)."""
    try:
        kept = json.loads(path.read_text(encoding="utf-8"))
        taken = dt.datetime.fromisoformat(kept["at"])
        age = (at - taken).total_seconds()
        billing = kept["billing"]
        if billing is not None:
            billing = {k: billing[k] for k in ("budget", "net", "through", "day_gross")}
            for k in ("budget", "net", "day_gross"):
                _amount(billing[k])
            if billing["through"] is not None:
                dt.date.fromisoformat(billing["through"])
    except (OSError, ValueError, KeyError, TypeError):
        return False, None, False
    fresh = kept.get("owner") == owner and kept.get("month") == at.strftime("%Y-%m")
    return fresh and 0 <= age < BILLING_FRESH, billing, kept.get("rechecked") is True


def billing(common: Path, env: dict[str, str], owner: str, at: dt.datetime,
            fresh: bool = False, recheck: bool = False) -> tuple[dict | None, bool]:  # fmt: skip
    """`owner`'s billing at `at` (602 R5), and whether a warning from it may be rechecked (655):
    from `BILLING_FILE` in the git common dir `common` while it is fresh for `owner` and the
    month, figures or a failure alike, making no call, rechecked only when that read wasn't
    itself a recheck; else, or with `fresh` or `recheck`, read again (`read_billing()`) and kept
    there, a failed read kept as one, `recheck` marked in it. A cache that can't be written is
    dropped."""
    path = common / BILLING_FILE
    if not (fresh or recheck):
        kept, held, rechecked = _cached(path, owner, at)
        if kept:
            return held, not rechecked
    got = read_billing(owner, env, at)
    body = {"owner": owner, "month": at.strftime("%Y-%m"), "at": at.isoformat(), "billing": got,
            "rechecked": recheck}  # fmt: skip
    temp = path.with_name(f"{BILLING_FILE}.{os.getpid()}.tmp")
    try:
        temp.write_text(json.dumps(body) + "\n", encoding="utf-8", newline="\n")
        os.replace(temp, path)
    except OSError:
        temp.unlink(missing_ok=True)
    return got, False


def _billing_place(root: Path, env: dict[str, str]) -> tuple[str | None, Path | None]:
    """The gate mirror's owner, from `git config gate.mirror`, and the git common dir; None for
    each that can't be read."""

    def git(*args: str) -> str:
        done = subprocess.run(
            ["git", *args], cwd=root, env=env, capture_output=True, text=True, encoding="utf-8",
            errors="replace", timeout=CALL_TIMEOUT,
        )  # fmt: skip
        return done.stdout.strip() if not done.returncode else ""

    mirror = mirror_of(git("config", "--get", KEY))
    common = git("rev-parse", "--path-format=absolute", "--git-common-dir")
    return (mirror.split("/", 1)[0] if mirror else None), (Path(common) if common else None)


def budget_figures(
    root: Path, env: dict[str, str], fresh: bool = False
) -> tuple[dict | None, str | None]:
    """The forecast's figures and its warning for the clone at `root` now, through the cache
    (`billing()`); (None, None) with no mirror, no common dir or no billing. Cached figures that
    would warn are read again and kept, once a day at most, and the new read alone decides (655),
    so a budget raised since the cache was taken clears the warning at the next gate."""
    owner, common = _billing_place(root, env)
    if owner is None or common is None:
        return None, None
    at = now()
    got, recheck = billing(common, env, owner, at, fresh)
    rows = billed_rows(common / BILLED_FILE)
    if recheck and forecast(got, rows, at) is not None:
        got, _ = billing(common, env, owner, at, recheck=True)
    if got is None:
        return None, None
    return figures(got, rows, at), forecast(got, rows, at)


def budget_warning(root: Path, env: dict[str, str]) -> str | None:
    """The warning a gate prints first (602 R9), or None: anything raised in reading or
    forecasting is None too, so the forecast never changes a gate (R7); a caught signal still
    stops it."""
    try:
        return budget_figures(root, env)[1]
    except Interrupted:
        raise
    except Exception:  # noqa: BLE001 - the forecast never changes a gate
        return None


def budget(root: Path, env: dict[str, str], fresh: bool = False) -> int:
    """`budget [--fresh]` (602 R10): the figures for the person, naming no owner or mirror, read
    through the cache, or with `fresh` read again and kept, so a raised budget clears the warning
    at once; exit 0 with figures, 75 with none."""
    got, warning = budget_figures(root, env, fresh)
    if got is None:
        print(
            "No budget figures: no gate mirror is set, no Actions budget stops usage, or the "
            "billing read failed (it needs `gh auth refresh -s admin:org`)",
            file=sys.stderr,
        )
        return FALLBACK
    runs_out = "spent" if got["left"] <= 0 else got["runs_out"] or "never, at no burn"
    print(f"left: ${got['left']:.2f}")
    print(f"rate a day: ${got['rate']:.2f}")
    print(f"runs out: {runs_out}")
    print(f"resets: {got['reset']}")
    print(f"warn: {'yes' if warning else 'no'}")
    if warning:
        print(warning)
    return PASSED


class Gate:
    """One remote attempt from `root`, under `env`; `cleanup()` undoes what it left on the
    mirror."""

    def __init__(self, root: Path, env: dict[str, str], mode: str = "round") -> None:
        self.root, self.mode = root, mode
        self.ids: list[str] = []
        self.env = {**env, "GIT_TERMINAL_PROMPT": "0", "GH_PROMPT_DISABLED": "1",
                    "GH_HOST": GH_HOST}  # fmt: skip
        self.redact: Callable[[str], str] = lambda text: text
        self.mirror = self.url = self.ref = ""
        self.run_id: int | None = None
        self.dispatched = 0.0
        self.pushed = self.finished = self.cleaned = False

    def say(self, text: str) -> None:
        """Print `text`, every mention of the mirror replaced."""
        print(self.redact(text), flush=True)

    def _call(self, argv: list[str], env: dict | None = None) -> subprocess.CompletedProcess:
        try:
            return subprocess.run(
                argv, cwd=self.root, env=env or self.env, capture_output=True, text=True,
                encoding="utf-8", errors="replace", timeout=CALL_TIMEOUT,
            )  # fmt: skip
        except FileNotFoundError:
            raise Fallback(f"`{argv[0]}` is not installed") from None
        except subprocess.TimeoutExpired:
            raise Fallback(f"`{argv[0]} {argv[1]}` took over {CALL_TIMEOUT}s") from None

    def git(self, *args: str, env: dict | None = None) -> subprocess.CompletedProcess:
        return self._call(["git", *args], env)

    def net(self, *args: str) -> subprocess.CompletedProcess:
        """A git call that reaches the mirror, signed in as `gh` is, and through no other
        credential helper."""
        helper = ("-c", "credential.helper=", "-c", "credential.helper=!gh auth git-credential")
        return self.git(*helper, *args)

    def gh(self, *args: str) -> subprocess.CompletedProcess:
        return self._call(["gh", *args])

    def tail(self, done: subprocess.CompletedProcess) -> str:
        """The last lines a failed call printed, for the reason a fallback gives."""
        text = (done.stderr or done.stdout or "").strip().splitlines()[-3:]
        return ("\n" + "\n".join(text)) if text else ""

    def attempt(self) -> int:
        """The remote attempt, to its verdict: 0 or 1, or `Fallback` raised."""
        if self.mode == "failed":
            # The red record is another worktree's file on this machine, never a runner's: its
            # ids are read here and travel in the scratch commit's message alone (572 R11).
            ids, why = failed_gate.named(
                self.env.get(failed_gate.GATE_ENV), self.env.get(failed_gate.ATTEMPT_ENV)
            )
            if ids is None:
                raise Fallback(f"the red gate record names no failed test ids ({why})")
            self.ids = ids
        mirror = mirror_of(self.git("config", "--get", KEY).stdout)
        if not mirror:
            raise Fallback(f"no gate mirror is set (`git config {KEY} <owner>/<name>` sets one)")
        self.mirror, self.url = mirror, f"https://github.com/{mirror}.git"
        self.redact = redactor(mirror)
        # The scratch commit carries the change's uncommitted folder, its run records included,
        # which never reach a public repo: only a mirror GitHub says is private gets it.
        private = self.gh("api", f"repos/{mirror}", "--jq", ".private", "--hostname", GH_HOST)
        if private.returncode or private.stdout.strip() != "true":
            raise Fallback("the gate mirror is not a private repo, or `gh` can't say it is")
        who = self.gh("api", "user", "--jq", ".login", "--hostname", GH_HOST)
        login = who.stdout.strip()
        if who.returncode or not LOGIN_SHAPE.match(login):
            raise Fallback("`gh` is not signed in" + self.tail(who))
        ident = gate_id()
        commit, tree = self.scratch_commit(ident)
        self.check_workflow(tree)
        self.sweep(login)
        self.push(commit, f"refs/gates/{login}/{ident}")
        pushed_at = clock()
        self.dispatch(commit, ident)
        self.find(ident, clock())
        return self.poll(pushed_at)

    def scratch_commit(self, ident: str) -> tuple[str, str]:
        """A commit of the worktree as it stands, staged, unstaged and untracked alike, ignored
        files left out, its one parent `HEAD`, made through a copy of the index outside the tree,
        so the real index, `HEAD` and every ref stay as they are; and its tree."""
        head = self.git("rev-parse", "--verify", "HEAD^{commit}")
        if head.returncode:
            raise Fallback("this checkout has no commit to build on")
        index = Path(
            self.git("rev-parse", "--path-format=absolute", "--git-path", "index").stdout.strip()
        )
        with tempfile.TemporaryDirectory(prefix="remote-gate-") as folder:
            copy = Path(folder) / "index"
            if index.is_file():
                shutil.copyfile(index, copy)
            env = {**self.env, "GIT_INDEX_FILE": str(copy)}
            added = self.git("add", "-A", env=env)
            self.carry_times(Path(folder), env)
            if self.mode == "round":
                self.carry_impact(Path(folder), env)
            tree = self.git("write-tree", env=env)
        if added.returncode or tree.returncode:
            raise Fallback("the worktree couldn't be written to a tree" + self.tail(tree))
        message = "\n".join([f"gate {ident}", *([""] if self.ids else []),
                             *(f"Failed: {i}" for i in self.ids)])  # fmt: skip
        made = self.git("commit-tree", "--no-gpg-sign", tree.stdout.strip(), "-p",
                        head.stdout.strip(), "-m", message)  # fmt: skip
        if made.returncode:
            raise Fallback("the scratch commit couldn't be made" + self.tail(made))
        return made.stdout.strip(), tree.stdout.strip()

    def times_file(self) -> Path:
        """Where the measured times are kept here: in the git common dir, which every worktree
        shares and no tree holds (576)."""
        common = self.git("rev-parse", "--path-format=absolute", "--git-common-dir")
        if common.returncode or not common.stdout.strip():
            raise Fallback("the git common dir couldn't be read")
        return Path(common.stdout.strip()) / TIMES_FILE

    def carry_times(self, folder: Path, env: dict) -> None:
        """Add the kept times to the temp index `env` names at `TIMES_PATH`, for the runner to
        split by; with none kept, or any step failing, the index is left as `git add -A` made it,
        and the split is by size."""
        try:
            times = read_times(self.times_file())
            if not times:
                return
            body = folder / "times.json"
            body.write_text(json.dumps(times, sort_keys=True, indent=0) + "\n", encoding="utf-8",
                            newline="\n")  # fmt: skip
            blob = self.git("hash-object", "-w", "--no-filters", str(body))
            if not blob.returncode:
                self.git("update-index", "--add", "--cacheinfo",
                         f"100644,{blob.stdout.strip()},{TIMES_PATH}", env=env)  # fmt: skip
        except Interrupted:
            raise
        except Exception:  # noqa: BLE001 - measuring never changes a gate
            return

    def carry_impact(self, folder: Path, env: dict) -> None:
        """Add the impact map and the round's full `SDLC_CHANGED` to the temp index `env` names
        at `IMPACT_PATH`, in one file, when `impact_gate.ruling()` lets the map narrow this
        round here (657 R10); otherwise, or with any step failing, `IMPACT_PATH` is taken out of
        the index `git add -A` made, so a file the worktree holds there never reaches the runner,
        and the runner narrows by nothing. A removal that fails is a `Fallback`."""
        carried = False
        try:
            m, _ = impact_gate.ruling(self.env, self.root)
            if m is not None:
                body = folder / "impact.json"
                changed = impact_gate.changed_of(self.env) or []
                body.write_text(json.dumps({"map": m, "changed": changed}, separators=(",", ":"))
                                + "\n", encoding="utf-8", newline="\n")  # fmt: skip
                blob = self.git("hash-object", "-w", "--no-filters", str(body))
                if not blob.returncode:
                    added = self.git("update-index", "--add", "--cacheinfo",
                                     f"100644,{blob.stdout.strip()},{IMPACT_PATH}",
                                     env=env)  # fmt: skip
                    carried = not added.returncode
        except Interrupted:
            raise
        except Exception:  # noqa: BLE001 - a carry that fails narrows nothing
            carried = False
        if not carried:
            gone = self.git("update-index", "--force-remove", "--", IMPACT_PATH, env=env)
            if gone.returncode:
                raise Fallback(f"{IMPACT_PATH} couldn't be kept out of the scratch commit"
                               + self.tail(gone))  # fmt: skip

    def keep_times(self) -> None:
        """Merge the times the run's log gives into the kept file, each file's newest, keeping
        only the files the tree's suite still has, as `split()` is given them (`suite_files()`,
        588), written whole through a temp file and only when it changed; anything failing leaves
        the file as it was and prints nothing, since measuring never changes a gate (576)."""
        try:
            logs = self.gh("run", "view", str(self.run_id), "--repo", self.mirror, "--log")
            found = log_times(logs.stdout) if not logs.returncode else {}
            if not found:
                return
            path = self.times_file()
            had = read_times(path)
            suite = {name for name, _ in suite_files(self.root)}
            merged = {k: v for k, v in (had | found).items() if k in suite}
            if merged == had:
                return
            temp = path.with_name(f"{TIMES_FILE}.{os.getpid()}.tmp")
            temp.write_text(json.dumps(merged, sort_keys=True, indent=0) + "\n", encoding="utf-8",
                            newline="\n")  # fmt: skip
            os.replace(temp, path)
        except Interrupted:
            raise
        except Exception:  # noqa: BLE001 - measuring never changes a gate
            return

    def log_billed(self, run: dict) -> None:
        """Append the finished `run`'s billed minutes (`billed_minutes()`) to `BILLED_FILE` in the
        git common dir, dropping rows older than `BILLED_KEEP` days, written whole through a temp
        file; anything failing leaves the file as it was and prints nothing, since measuring never
        changes a gate (602 R4)."""
        try:
            row = {"at": now().isoformat(), "minutes": billed_minutes(run)}
            path = self.times_file().with_name(BILLED_FILE)
            write_billed(path, [*billed_rows(path), row], now())
        except Interrupted:
            raise
        except Exception:  # noqa: BLE001 - measuring never changes a gate
            return

    def check_workflow(self, tree: str) -> None:
        """Refuse a mirror whose `main` copy of `gate.yml` is missing or isn't the tree's: the
        run takes its YAML from `main`, never from the scratch commit."""
        mine = self.git("rev-parse", f"{tree}:{WORKFLOW}")
        if mine.returncode:
            raise Fallback(f"this tree has no {WORKFLOW}")
        theirs = self.gh("api", f"repos/{self.mirror}/contents/{WORKFLOW}?ref=main", "--jq", ".sha",
                         "--hostname", GH_HOST)  # fmt: skip
        if theirs.returncode:
            if "404" in theirs.stderr or "Not Found" in theirs.stderr:
                raise Fallback(f"the gate mirror's main has no {WORKFLOW}: see {UPDATE_STEP}")
            raise Fallback(f"the gate mirror's {WORKFLOW} couldn't be read" + self.tail(theirs))
        if theirs.stdout.strip() != mine.stdout.strip():
            raise Fallback(
                f"the gate mirror's {WORKFLOW} differs from this tree's: see {UPDATE_STEP}"
            )

    def sweep(self, login: str) -> None:
        """Delete this login's refs on the mirror older than `STALE`, a killed gate's orphans,
        never another login's or a fresh one; a failed delete waits for the next sweep."""
        prefix = f"refs/gates/{login}/"
        listed = self.net("ls-remote", "--refs", self.url, f"{prefix}*")
        if listed.returncode:
            raise Fallback("the gate mirror couldn't be read" + self.tail(listed))
        at = now()
        old = [
            ref
            for ref in (line.split("\t", 1)[-1] for line in listed.stdout.splitlines())
            if ref.startswith(prefix) and "/" not in ref[len(prefix) :]
            and stale(ref[len(prefix) :], at)
        ]  # fmt: skip
        if old:
            gone = self.net("push", "--no-verify", self.url, *(f":{ref}" for ref in old))
            self.say(
                f"Swept {len(old)} stale gate ref(s)" + ("" if not gone.returncode else ": refused")
            )

    def push(self, commit: str, ref: str) -> None:
        """Push the scratch commit to `ref` on the mirror, retried once when refused."""
        for attempt in (1, 2):
            done = self.net("push", "--no-verify", self.url, f"{commit}:{ref}")
            if not done.returncode:
                self.pushed, self.ref = True, ref
                self.say(f"Pushed the scratch commit to the gate mirror ({ref.rsplit('/', 1)[1]})")
                return
            self.say(
                f"The push to the gate mirror was refused (attempt {attempt})" + self.tail(done)
            )
        raise Fallback("the push to the gate mirror was refused twice")

    def dispatch(self, commit: str, ident: str) -> None:
        # A landing's full gate and a bisect leave nothing out, whatever `SDLC_CHANGED` holds.
        given = self.env.get("SDLC_CHANGED") if self.mode == "round" else None
        changed, changed_set = reduced_changed(given)
        done = self.gh(
            "workflow", "run", "gate.yml", "--repo", self.mirror, "--ref", "main",
            "-f", f"ref={commit}", "-f", f"id={ident}", "-f", f"changed={changed}",
            "-f", f"changed_set={changed_set}",
        )  # fmt: skip
        if done.returncode:
            raise Fallback("the dispatch was refused" + self.tail(done))

    def find(self, ident: str, dispatched: float) -> None:
        """The dispatched run's id, by its title, `gate <id>`, looked for every `POLL` seconds
        for `START_WAIT`."""
        self.dispatched = dispatched
        while True:
            listed = self.gh(
                "run", "list", "--repo", self.mirror, "--workflow", "gate.yml", "--event",
                "workflow_dispatch", "--limit", "20", "--json", "databaseId,displayTitle",
            )  # fmt: skip
            try:
                runs = json.loads(listed.stdout) if not listed.returncode else []
            except ValueError:
                runs = []
            found = [r for r in runs if r.get("displayTitle") == f"gate {ident}"]
            if found:
                self.run_id = int(found[0]["databaseId"])
                self.say(f"Remote gate run {self.run_id} dispatched")
                return
            if clock() - dispatched >= START_WAIT:
                raise Fallback(f"the dispatched run never appeared within {START_WAIT}s")
            sleep(POLL)

    def poll(self, pushed_at: float) -> int:
        """Read the run every `POLL` seconds to its verdict, within `START_WAIT` of the dispatch
        for a job to start and `BUDGET` of the push for the whole."""
        while True:
            viewed = self.gh("run", "view", str(self.run_id), "--repo", self.mirror,
                             "--json", "status,conclusion,jobs")  # fmt: skip
            try:
                run = json.loads(viewed.stdout) if not viewed.returncode else {}
            except ValueError:
                run = {}
            said = verdict(run) if run else None
            if said is not None:
                self.finished = True
                code, why = said
                # 602 R4: whatever the verdict, 75 included, before it is acted on.
                self.log_billed(run)
                if code == FALLBACK:
                    raise Fallback(why)
                # 575 R7: before the verdict's own lines, so a red run's last is still its number.
                if (took := check_seconds(run)) is not None:
                    self.say(f"{CHECK_LINE} {took}")
                self.keep_times()
                if code == RED:
                    self.report_red(why)
                else:
                    self.say(f"Remote gate passed: run {self.run_id}")
                return code
            if run and not started(run) and clock() - self.dispatched >= START_WAIT:
                raise Fallback(f"no job started within {START_WAIT}s")
            if clock() - pushed_at >= BUDGET:
                raise Fallback(f"the remote gate's budget of {BUDGET}s is spent")
            sleep(POLL)

    def report_red(self, why: str) -> None:
        """The failed gate steps' lines, then their summary, then the run's number, last."""
        logs = self.gh("run", "view", str(self.run_id), "--repo", self.mirror, "--log-failed")
        lines = failure_lines(logs.stdout)
        for line in lines:
            self.say(line)
        for line in summary(lines):
            self.say(line)
        self.say(f"{failed_gate.REMOTE_RED}{why}): run {self.run_id}")

    def cleanup(self) -> None:
        """Cancel a run still going and delete the pushed ref, once; a failed delete is left to
        the next sweep and changes no verdict."""
        if self.cleaned:
            return
        self.cleaned = True
        try:
            if self.run_id is not None and not self.finished:
                self.gh("run", "cancel", str(self.run_id), "--repo", self.mirror)
                self.say(f"Cancelled remote gate run {self.run_id}")
            if self.pushed:
                gone = self.net("push", "--no-verify", self.url, f":{self.ref}")
                if gone.returncode:
                    self.say("The gate ref couldn't be deleted; the next gate sweeps it")
        except Fallback as why:
            self.say(f"Cleanup stopped: {why}; the next gate sweeps the ref")


SIGNALS = [
    getattr(signal, name) for name in ("SIGTERM", "SIGINT", "SIGHUP") if hasattr(signal, name)
]


def _interrupt(signum: int, _frame: object) -> None:
    for each in SIGNALS:
        signal.signal(each, signal.SIG_IGN)
    raise Interrupted(signum)


def run(root: Path, env: dict[str, str], mode: str = "round") -> int:
    """The local side: the remote attempt's exit, 75 for any fault of the remote's, and its mirror
    ref and run cleaned up whatever ended it, a caught signal included. `mode` is `round`, the
    round gate; `full`, a landing's whole gate; or `failed`, a bisect's run of the ids the red
    record names (572 R11)."""
    gate = Gate(root, env, mode)
    local = LOCAL_GATES[mode]
    before = {each: signal.signal(each, _interrupt) for each in SIGNALS}
    try:
        # 602 R9: the warning first, before the push, whatever the exit.
        if (warning := budget_warning(root, env)) is not None:
            gate.say(warning)
        return gate.attempt()
    except Fallback as why:
        gate.say(f"The remote gate couldn't run: {why}. The gate to run here: {local}.")
        return FALLBACK
    except Interrupted as caught:
        gate.say(f"The remote gate was stopped by signal {caught.signum}")
        return 128 + caught.signum
    except Exception as error:  # noqa: BLE001 - a fault of the helper's reads as the remote's
        gate.say(f"The remote gate couldn't run: {type(error).__name__}: {error}. "
                 f"The gate to run here: {local}.")  # fmt: skip
        return FALLBACK
    finally:
        try:
            gate.cleanup()
        finally:
            for each, handler in before.items():
                signal.signal(each, handler)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    modes = {("run",): "round", ("run", "--full"): "full", ("run", "--failed"): "failed"}
    if (mode := modes.get(tuple(args))) is not None:
        return run(Path.cwd(), dict(os.environ), mode)
    if args in (["budget"], ["budget", "--fresh"]):
        return budget(Path.cwd(), dict(os.environ), fresh=len(args) == 2)
    if len(args) == 3 and args[0] == "shard" and args[1].isdigit() and args[2].isdigit():
        i, n = int(args[1]), int(args[2])
        if 1 <= i <= n:
            return shard(i, n, Path(__file__).resolve().parents[1], dict(os.environ))
    print("usage: remote_gate.py run [--full | --failed] | budget [--fresh] | shard <i> <n>",
          file=sys.stderr)  # fmt: skip
    return USAGE


if __name__ == "__main__":
    sys.exit(main())
