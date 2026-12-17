---
id: 408
slug: four-test-gaps
tier: 1
impact: none
stage: shipped
created: 2026-12-17
opened: 2026-12-16T22:17Z
updated: 2026-12-17
shipped: 2026-12-17
idea: 2026-12-13-13
depends_on:
serves: none
origin: self
---

# 408 — Four small gaps in the tests: a timed holder, an unpinned digest argument, a mute git helper and a stale comment

## Problem

Reviews of earlier changes left four small test gaps, each filed and left:

- **A holder released on a timer (nit 2026-12-13-18).** `tests/test_gate_queue.py:849` starts
  `_holder(root, tmp_path, seconds=1.0)`, which gives the waiter under a second to get past its
  grace while the slot is still held. On a loaded machine it can miss the `slots` wait and fail
  its `noted == [...]` assertion: a flake waiting for a busy gate.
- **`run_digest()`'s `round_check` argument is pinned only at the function (nit 2026-12-08-36).**
  `tests/test_factory.py` tests `run_digest()` with a `round_check` directly, but no test sets one
  on the base branch and runs `start`, `hold` and the release, so dropping the argument at one of
  its four call sites would pass, and a held build would then read as a changed run.
- **A test helper that hides git's error (nit 2026-12-16-16).** `tests/test_retro.py`'s `_git`
  helper (line 63) runs git with `capture_output=True` and raises `CalledProcessError`, so a
  failing call shows no stderr. On 2026-12-16 one gate went red on
  `test_the_architecture_block_stays_small_however_large_the_repo` (a `git commit` exited 128) and
  the cause couldn't be read.
- **A stale comment (2026-12-13-13).** The comment above `SHARED_CHILDREN` in
  `tests/test_modules.py` (line ~916) still says the check, the build and `claude` take "the share
  of `gate_jobs`"; it is now a step's share of `[machine] slots`.

## Outcome

- The gate-queue test releases its holder once the waiter's ticket reads `slots`, not on a timer,
  so it passes however slowly the waiter starts, and still fails if the waiter never waits.
- A test sets a `round_check` on the base branch and runs `start`, `hold` and the release, and fails
  if any of `run_digest()`'s call sites drops the argument (so a held build reads as unchanged).
- `test_retro.py`'s `_git` puts git's stderr (and the command) in the failure it raises, and a test
  shows a failing call's message carries it.
- The `SHARED_CHILDREN` comment names a step's share of `[machine] slots`.
- `./check.sh` passes.

## Affected

- **Area:** the test suite only.
- **Files & components:** `tests/test_gate_queue.py`, `tests/test_factory.py` (or the test file
  beside `start` and `hold`'s tests), `tests/test_retro.py`, `tests/test_modules.py`.
- **Downstream:** every gate, which loses one timing flake and gains a readable git failure.
- **Contracts:** no plugin code changes.

## Constraints

- No assertion is loosened; the holder test still proves the waiter waited on `slots`.
- No plugin script changes.

## Open questions

None.

## Approach

In `tests/test_gate_queue.py`, replace the timed holder with one released when the waiter's
ticket is read as `slots` (poll the queue with a bounded deadline, as the file's other waits do).
Beside `start` and `hold`'s tests, add one that sets `[commands] round_check` on the base branch,
holds a change, and checks the release still reads the same run. In `tests/test_retro.py`, catch
`CalledProcessError` in `_git` and raise with git's stderr and the command in the message, plus a
small test of it. Reword the `SHARED_CHILDREN` comment.

Nits taken in: 2026-12-13-18, 2026-12-08-36, 2026-12-16-16.
