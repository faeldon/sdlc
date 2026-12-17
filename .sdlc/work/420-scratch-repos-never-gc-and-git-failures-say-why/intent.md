---
id: 420
slug: scratch-repos-never-gc-and-git-failures-say-why
tier: 1
impact: none
stage: shipped
created: 2026-12-17
opened: 2026-12-17T09:35Z
updated: 2026-12-17
shipped: 2026-12-17
idea: [2026-12-17-11, 2026-12-17-14]
depends_on:
serves: [O3]
origin: self
---

# 420 — Scratch repos never run git's background gc, and a failing git call in a test says why

## Problem

The most common cause of a red gate on 2026-12-17 was a test's scratch repo where a plain `git`
call exited 128, each time in a different test, each passing when run alone and in the next full
check. It hit 403, 408, 414 (twice) and 416, in `test_retro.py`
(`test_the_architecture_block_stays_small_however_large_the_repo`: `git commit` → "fatal: could not
parse HEAD"), `test_factory_seed.py` and `test_surface.py` (`test_growth_reads_each_release_tag`:
`git add -A`). Each one cost a builder's fix session and another seven-minute gate, and one more
would have stopped a change for a fault outside it.

Two things are wrong:

- **The likely cause is never switched off (nit 2026-12-17-6).** Tests make thousands of commits
  in scratch repos, and git's `gc --auto` (and `maintenance --auto`) detaches into the background
  after a commit, repacking refs while the test's next command reads `HEAD`. On a loaded machine
  the window widens. `tests/conftest.py`'s session fixture `git_identity()` already writes one
  global config every test and child reads (353, 413), but it sets no `gc.auto`.
- **The failure never says why (2026-12-17-11, 2026-12-17-14).** The 46 `_git` helpers across
  `tests/` raise `subprocess.CalledProcessError` from `check=True` with output captured, and
  pytest's report shows only the command and exit code, never git's stderr. 408 fixed this for
  `test_retro.py`'s helper alone; every other helper still hides it, so no gate record of these
  flakes says what git complained about.

## Outcome

- The session's global git config in `git_identity()` sets `gc.auto = 0` and
  `maintenance.auto = false`, so no scratch repo in any test, or any child process a test starts,
  runs git's automatic gc or maintenance; a test asserts both settings reach a child `git config`.
- When a test fails on a `subprocess.CalledProcessError`, its failure report shows the command's
  captured stderr (and stdout when stderr is empty), from one place in `tests/conftest.py` (a
  pytest hook), so all 46 helpers are covered without editing each; a test shows a failing git call's
  report carries git's message.
- No production code changes; `./check.sh` passes.
- **Moves O3:** fewer red gates for faults outside the change, so fewer builder fixes and stops.

## Affected

- **Area:** the test suite's shared fixtures.
- **Files & components:** `tests/conftest.py`, and a test file for the two checks (for example
  `tests/test_suite_shape.py` or a new one).
- **Downstream:** every test that makes a scratch repo; every gate's flake rate.
- **Contracts:** tests read no person's global or system git config (353, 413); the fixture stays
  session-scoped on its own `MonkeyPatch`; the suite stays portable (the Windows job).

## Constraints

- Tests only; no change to `scripts/` or `plugins/`.
- The stderr hook only adds to a failure's report; it never changes a test's outcome.

## Open questions

- None. If the flake persists with gc off, the stderr now in the report says what to look at next.

## Approach

In `git_identity()`, add `[gc]\n\tauto = 0\n[maintenance]\n\tauto = false\n` to the config it
writes, and a test that a child `git config --get gc.auto` and `maintenance.auto` read them. Add a
`pytest_runtest_makereport` hook (or `pytest_exception_interact`) in `tests/conftest.py` that, for
a call-phase failure whose exception is a `CalledProcessError`, appends its `stderr` (else
`stdout`) as a report section, and a test (via `pytester` or a direct call to the hook) that a
failing git call's report includes git's message. Leave the individual `_git` helpers as they are.
Nits taken in: 2026-12-17-6.
