---
id: 669
slug: fake-gh-in-process
tier: 2
impact: none
stage: shipped
created: 2026-12-29
opened: 2026-12-29T01:04Z
updated: 2026-12-29
shipped: 2026-12-29
idea: 2026-12-29-1
depends_on:
serves: [O6]
origin: self
---

# 669 — The tests' fake gh runs in the test's own process

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The suite drives GitHub through a fake `gh`, a Python script the `gh` fixture writes to `PATH`
(`tests/conftest.py`). Every call the tracker makes starts a Python interpreter to run it. In the
run measured on 2026-12-29 that was 16,484 starts across 1,120 test cases, about 43 ms each: about
704 of the run's 8,171 test-seconds, the largest single cost in the suite that is not git. The
remote gate's tests carry a second, smaller fake of their own (656 calls).

Nothing about what those tests prove needs a process. All but 25 of the calls go through one
function, `Tracker._gh` (`scripts/trackers/github.py`), which already reduces a `gh` run to its
exit, output and error text. One call does not: `gh auth token` is run directly at
`scripts/trackers/github.py:716`, so a stand-in behind `_gh` would miss it.

The gate is what every factory round and every landing waits on, so its seconds are paid many
times a day.

## Outcome

- A test that takes the `gh` fixture gets the fake's answer inside its own process, behind
  `Tracker._gh`, with no interpreter started per call. The state file stays the one store, so a
  test that writes it, a real child that reads it and the fake agree as they do today.
- A small set of tests, named in one place and pinned by a test, still runs `gh` as a real
  process: the ones that prove a timeout, a hang, a missing `gh` on `PATH`, or a child process
  that runs `gh` itself.
- The tracker's `gh auth token` call goes through `_gh` like every other.
- A run measured the same way (`data/spawnprof.py`, in the review's report folder) shows the
  fake-`gh` starts down from 16,484 to those of the named set and of real children, and no test
  is renamed, merged or deleted.

## Adds or removes

It removes a process per `gh` call from about 1,100 tests. It adds one stand-in in the tests'
harness, a marker for the tests kept on a real process, and a test pinning that set by name. The
marker and its pin are a prescription: without them, a timeout test moved in-process by mistake
would pass without ever timing out, and nothing else would say so. Making the script itself
faster (a compiled fake, a lighter interpreter start) would keep the process and most of its cost.

## Affected

- **Area:** the tests' harness, and one call in the GitHub tracker.
- **Files & components:** `tests/conftest.py` (the fake and the `gh` fixture),
  `scripts/trackers/github.py` (the `gh auth token` call), `tests/test_pr_reading.py` and the
  other files whose tests stay on a real process, `tests/test_remote_gate.py` (its own fake),
  `tests/impact_gate.py`, `pyproject.toml` (the marker), `docs/CONTRIBUTING.md` (which says GitHub
  is driven through a fake `gh` on `PATH`).
- **Downstream:** no host: nothing shipped changes behaviour. The one production edit routes an
  existing call through an existing function.
- **Contracts:** core never calls `gh` itself (`tests/test_sdlc.py`,
  `test_core_never_calls_gh_itself`), so the stand-in lives in `tests/`; a module in
  `scripts/trackers/` becomes an archive target; `scripts/trackers/` is `[review] sensitive`;
  `tests/in_process.py`'s swapped environment and its module-cache reset.

## Constraints

- No test is renamed, merged or deleted: a red train tip is bisected by test id.
- The stand-in is undone at teardown, so a patched tracker never reaches a real-process test later
  on the same worker.
- A failure inside the fake stays a non-zero exit with its text on stderr, as a process gives
  today, never an exception inside the tracker.
- `gh` is still found on `PATH` by code that looks for it, and by real child processes.
- Every figure above is from one measured run; the saving is re-measured after the change, not
  assumed.

## Open questions

- ~~How does the stand-in reach each loaded copy of `sdlc.py`: does the fixture wrap every copy it
  finds, or does each test file hand its module in?~~ Resolved: the `gh` fixture wraps every loaded copy (spec R3, R9)
- ~~Is the fake still written to `PATH` for every test, with `shutil.which` left alone?~~ Resolved: yes (spec R4)
- ~~What does a hang knob (`FAKE_GH_SLEEP`, a held `FAKE_GH_HOLD_PR`) do when the fake runs
  in-process: fail the test and name the marker, or something else?~~ Resolved: it answers exit 1 naming the marker, and the fixture's teardown fails the test (spec R8)
- ~~Does the `gh auth token` edit ride in this change, or land first on its own, being the only
  production line and the only sensitive path?~~ Resolved: it rides in this change (spec R11)
- ~~Is the remote gate's own fake part of this change, or a later one after a re-measure?~~ Resolved: it is part of this change, from its test file alone (spec R12, R16)
