---
id: 647
slug: tests-pass-by-the-code-alone
tier: 1
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-28T02:08Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-5
depends_on:
serves: [O3]
origin: self
fixes: [2026-12-28-5]
---

# 647 — Three tests pass or fail by the code alone

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A builder's full check goes red on a test that passes when run again with nothing changed, and each
red costs a full suite re-run (about 7 m) and, at a landing, a red tip and a bisect. In 4 of 72
build sessions (564 to 635) it was one of these:

- `tests/test_machine.py::test_every_captured_run_leaves_one_stage_line[bash]`, exit 141 (SIGPIPE),
  in 616, after 611 last changed it. 622 since rewrote its `stopped` call so its first stage
  writes nothing; whether that closed the race, or another of its piped calls can still die of a
  broken pipe, isn't known.
- `tests/test_machine.py::test_a_staged_command_behaves_as_it_would[set…]` (a `set -o noclobber`
  or `set -v` case of `STAGED_ALIKE`), in 607: the bare and the staged run of the same command
  gave different bytes or exits once.
- `tests/test_release_pull_request.py::test_a_tracked_name_that_isn_t_utf_8_round_trips_through_a_proposal[after_bump-disk]`,
  in 593.
- one more in 619, whose failing test the record didn't keep.

Each should pass or fail by the code alone. Beside it, nit 2026-12-28-2: the printed way-on and
`undo` commands in `plugins/factory/scripts/train.py` put the worktree path in unquoted
(`git -C {tree} reset --keep …`, at `_left_way_on()`, `_rounds_way_on()` and the `undo` near line
1030), so a pasted command breaks when the path holds a space.

## Outcome

- Each of the three named tests passes or fails by the code alone: its cause found and fixed in the
  test (or in the code, where the code is what races), not by a retry, a skip, a longer timeout or a
  `flaky` mark. The change says, for each, what made it fail and why the fix removes it.
- A loop of each, beside load (`pytest -n auto` on the rest of the suite, or a stress loop the
  builder names), runs at least 200 times with no failure, recorded in the build report; the 619
  failure is looked for in its records and named if found.
- Every printed command in `train.py` that names a worktree path quotes it (`shlex.quote`), as the
  file's other printed commands already do, with a test on a path holding a space.

## Adds or removes

Removes a cause of red gates; adds no machinery. A retry wrapper or a `pytest-rerunfailures` mark
was turned down: it would hide a real fault in the code these tests cover (command-run's capture,
release's proposal of odd names) the next time one appears.

## Affected

- **Area:** this repo's tests, and the factory's printed way-on commands.
- **Files & components:** `tests/test_machine.py`, `tests/test_release_pull_request.py` and its
  helpers, possibly `plugins/factory/scripts/factory.py`'s command-run capture or `scripts/` release
  code if the race is there, and `plugins/factory/scripts/train.py`'s way-on text.
- **Downstream:** every gate; a person pasting a way-on command.
- **Contracts:** the way-on wording keeps its shape; only the path is quoted.

## Constraints

- No retry, skip, `xfail`, rerun plugin or widened timeout as the fix.
- A fix in factory or release code keeps its behaviour for every case the tests pin.

## Open questions

- If a cause can't be found for one test within the build, does it ship with the other two?
  Recommended, not decided: yes, the unfound one named in the report with what was tried, and the
  bug's entry kept open for it (not retired by `fixes:`).

## Approach

For each test: read it and the code it runs, reproduce under load (a loop with the rest of the
suite running beside it), find the cause from the failing output (a pipe stage killed by SIGPIPE
when a later stage exits first, a `set` option leaking between the bare and staged runs, a
filesystem or git timing on the odd-named file), and fix that cause, test-first where the fault is
in the code. Then run each test in a loop under load and record the counts. For the nit, quote the
tree in `_left_way_on()`, `_rounds_way_on()` and the `undo` with `shlex.quote` (as line 1740 does)
and add a test with a worktree path holding a space.

Nits taken in: 2026-12-28-2.
