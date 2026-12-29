---
id: 670
slug: tests-fewer-launches-one-parse-no-clock-waits
tier: 2
impact: none
stage: shipped
created: 2026-12-29
opened: 2026-12-29T01:05Z
updated: 2026-12-29
shipped: 2026-12-29
idea: 2026-12-29-2
depends_on:
serves: [O6]
origin: self
---

# 670 — Tests launch fewer children, parse the scripts once and wait on events

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Three costs in the suite come from how tests are written, not from any shipped script. The figures
are from one quiet run on 2026-12-29 (11,396 cases, 8,171 test-seconds).

- **Real launches where none is needed.** The run started 827 `uv` children, 359 s of them.
  `tests/test_factory_seed.py` started 475 and `tests/test_factory_spike.py` 73, two thirds
  between them, to run `sdlc.py` commands that `tests/in_process.py` already runs in the test's
  own process for the train and landing tests. Smaller repeats sit in the tune, fresh, evals,
  patch-round marshal, loop, autopilot and decisions tests.
- **The scripts parsed again and again.** Tests that read the scripts' source parse the two
  17,000-line files afresh in nearly every case: `tests/test_modules.py` spends 49 s of its 62 s
  on its own CPU, `tests/test_windows.py` 19 of 21 s, and the push guard in `tests/test_skills.py`
  re-splits each whole file once per function, about 17 s for two tests.
- **Wall-clock assertions and fixed sleeps.** Thirteen findings name tests that assert on elapsed
  seconds, order events by sleeping, or race a timer started before the step it times. A busy
  machine can fail them with nothing wrong in the code; `test_the_set_passes_within_its_budget`
  did so during the review's own measuring run. Others wait out a real limit in full after what
  they check has already happened.

## Outcome

- The seed and spike tests, and the smaller launches the notes name, run `sdlc.py` in the test's
  own process, each file keeping a named set of tests on real processes. A run measured the same
  way shows the `uv` children down from 827 by about 650, less what the kept tests start.
- Each test file that reads the scripts' source parses each script once. The own-CPU seconds of
  `tests/test_modules.py`, `tests/test_windows.py` and the two push-guard tests fall, and the
  seven planted push cases still fail as they do today.
- The named clock-sensitive tests wait on what happened (a marker, a signal, a count) instead of
  on elapsed time, and the named fixed waits are shortened only where the notes say it is safe.
  Repeated runs of the touched tests beside a full suite stay green.
- No file under `scripts/` or `plugins/factory/scripts/` changes, and no test is renamed, merged
  or deleted.

## Adds or removes

It removes child processes, repeated parses and waits from the tests. It adds little: more test
ids in the real-process boundary set, a parse memo inside each file that needs one, and at most
one small public helper in `tests/in_process.py` for running `sdlc.main()`. No rule, check or
refusal is added to the plugin.

## Affected

- **Area:** the tests and their harness only.
- **Files & components:** `tests/test_factory_seed.py`, `tests/test_factory_spike.py`,
  `tests/in_process.py`, `tests/test_land.py`, `tests/test_modules.py`, `tests/test_windows.py`,
  `tests/test_skills.py`, `tests/test_machine.py`, and the other test files the design notes list
  for each part; `pyproject.toml` and `docs/CONTRIBUTING.md` where they name the boundary set.
- **Downstream:** no host. The gates (`check.sh`, the round gate, the remote gate) run these
  tests, so every factory round and landing reads the result.
- **Contracts:** `REAL_PROCESS_TESTS` and `test_the_boundary_set_is_named`;
  `tests/in_process.py`'s refusal of a script process and its cache reset; a red train tip is
  rerun by test id; `portable` tests run on Windows; `tests/test_suite_shape.py`; the names AGENTS.md
  and other tests cite (`test_only_the_named_steps_push`, `test_the_push_guard_reaches_closing_py`).

## Constraints

- If a piece turns out to need a seam in a shipped script, it leaves this change.
- A cached parse tree is handed out read-only; a test that edits a node copies it first.
- An upper bound on time is replaced by a signal, never just removed; a shortened limit keeps the
  assertion that the limit bit.
- `tests/test_adoption.py`'s real `uv` runs stay: an invariant owes them.
- Another seed keeps four `tests/test_pr_reading.py` tests on a real `gh` process; this change
  shortens their limits and keeps their names.
- Every saving is the review's estimate; each part is re-measured after it is built.

## Open questions

- ~~The three parts are unrelated. Are they built as one change, as asked here, with each part kept
  apart in the diff, or does a part that misbehaves leave the change so the others can land?~~ Resolved: one change, its requirements grouped by part, approved as drafted; a part that misbehaves can be moved out
- ~~Do the two findings outside the three parts ride along: `check.sh`'s stand-in `uv` starting an
  interpreter every step, and the three browser tests waiting out the page's 2 s poll?~~ Resolved: no, neither is taken (spec R22 keeps `check.sh` untouched)
- ~~Are the five one-line wrapper tests in `tests/test_modules.py` kept (the notes recommend keeping
  them, since the memo makes them nearly free and each carries a requirement id)?~~ Resolved: yes, kept (spec R10)
- ~~Where does the boundary set for the newly converted files live: in the one `REAL_PROCESS_TESTS`,
  with its pinning test reading every file that turns the mode on?~~ Resolved: in the one `REAL_PROCESS_TESTS`, its pinning test reading every file that names the marker (spec R3)
- ~~How does `tests/test_evals.py` call `sdlc.main()`: through a small public helper in
  `tests/in_process.py`, which brings the train and landing tests into the change's rounds?~~ Resolved: through `in_process.run_main()` (spec R6)
- ~~Do the slot-expiry tests keep a grace (`SLOT_POLL` 0.02 with `SLOT_WAIT` 0.26)?~~ Resolved: yes (spec R18)
- ~~Is the static set's budget read as the child's CPU time instead of wall-clock time?~~ Resolved: yes (spec R16)
