# 408 — Plan

> Four test-only fixes, one slice each. No plugin script changes.

## Files to change

- `tests/test_gate_queue.py`: `test_a_wait_that_switches_cause_says_so_and_splits_its_seconds`
  stops releasing its holder on a 1.0 s timer. It starts `_holder()` with its long default and
  a watcher thread that polls the recorded `noted` list (bounded by `_until`'s deadline, as the
  file's other waits are) until the waiter's ticket has read `slots`, then kills the holder.
  If the waiter never notes `slots`, the watcher gives up at its deadline and kills the holder
  anyway, so the test ends and fails on its unchanged `noted == [...]` assertion.
- `tests/test_holding.py`: a new test beside `test_the_run_fields_are_the_run_start_names`. Its
  base branch sets `[commands] check` and `round_check`. It runs `start` (the build form's call
  site), `hold --approves --run` (the `hold --run` site), then, once the wait has closed, `start`
  (the release check's site) and `hold --release`. Asserts: `start`'s `hold.run` is the digest
  *with* the round check, and differs from the digest without it; `hold` takes it; the release
  `starts` with no `why`; `hold --release` succeeds. Dropping the argument at any one of these
  three sites makes two digests disagree, so the test fails.
- `tests/test_factory_seed.py`: the seed form's call site (`cmd_seed_start`). A held seed on a
  host whose base branch sets `round_check` gives a `hold.run` equal to the digest with the
  round check. It reuses `_seeded()` and the held-seed test's setup.
- `tests/test_retro.py`: `_git` catches `CalledProcessError` and raises an `AssertionError`
  naming the command, its exit code and git's stderr, `from` the original. A new small test
  runs a failing git call through it and checks that the message carries the stderr and the
  command.
- `tests/test_modules.py`: the comment above `SHARED_CHILDREN` says a step's share of
  `[machine] slots`, not "the share of `gate_jobs`".

Reused: `_holder`, `_kill` and `_until` (gate queue); `_host`, `_open`, `_close`, `_waits`, `_run`
and `_write` (holding); `_seeded`, `Session` and `cmd_seed_spec` (seed).

## Work order

1. The `_git` stderr fix, with its test (red: the message carries no stderr today).
2. The round-check run across start, hold and release, plus the seed site. Red: shown by
   temporarily dropping the argument at a call site and seeing the test fail, then restoring it.
3. The gate-queue holder. Red: shown by temporarily delaying the waiter's start past the old
   1.0 s timer and seeing the old form fail, then the new form pass under the same delay.
4. The comment.

## Tests

- Outcome 1 (holder): the rewritten gate-queue test.
- Outcome 2 (round_check): the new holding test and the new seed test.
- Outcome 3 (`_git`): the new retro test.
- Outcome 4 (comment): only a revert could undo it, so it gets an acceptance check in
  `checks.md` rather than a suite test.

## Rollback

`git revert` undoes everything. Nothing is written outside the tree.
