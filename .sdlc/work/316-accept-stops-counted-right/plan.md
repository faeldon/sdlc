# Plan

> How 316 is built, written after reading the code: the files it changes, the order, the tests.

## Files to change

- `plugins/factory/scripts/factory.py`: `cmd_accept()` passes a `By:` line to `_accept_attempt()`
  when a loop runs it: `TRAIN_BY` (`By: train`) under the train's marker
  (`loop_marker(landing.TRAIN_RUN_ENV)`, set only on a `train --run` child, `RUN_STEPS`' `accept`),
  else `AUTOPILOT_BY` (`By: autopilot`) under autopilot's (`autopilot.land_batch()` runs `accept`
  itself before its train). Reuses `_write_accept()`'s `by`, which `precheck` already passes. A
  person's run, at the landing's Step 3 or behind a train's `accept` stop, has no marker and
  writes no `By:` line, as today.
- `scripts/factory_records.py`: copies of `TRAIN_BY` and `AUTOPILOT_BY`; `landing_accepts()`
  counts an attempt only when it carries none of the three unasked lines (`UNASKED_BY`).
- `tests/test_modules.py`: pins the two new names to `factory.py`'s, beside `PRECHECK_BY`.
- `plugins/factory/scripts/landing.py`: `_land_readiness()` asks for `accept` (`before`) on a change
  shipped whose commit was refused (`_commit_failed()`) as at `stage: test`, and `cmd_land()`'s
  rerun branch refuses with the same words before it writes anything.
- `docs/REFERENCE.md`: `accept_stops` says which attempts count.

## Work order

1. The rerun refusal: test, then `_land_readiness()` and `cmd_land()`.
2. The loops' `By:` lines and the reader: test, then `factory.py`, `factory_records.py`, the pin,
   REFERENCE.md.

## Tests

- `tests/test_land.py::test_a_persons_rerun_after_a_refused_commit_asks_for_accept`: shipped,
  commit refused, `checks.md` edited; `land --by person` is refused naming `accept`, nothing
  committed; after `accept` passes, the rerun commits. (Outcome 2.)
- `tests/test_land.py::test_only_a_persons_accept_is_a_stop`: one record holding a `precheck`
  attempt, a train loop's, autopilot's and a person's counts one stop, and each loop's attempt
  carries its line. (Outcome 1.)
- Existing landing and retro tests unchanged (Outcome 3).

## Rollback

Nothing outside git: `git revert` undoes it. Records written meanwhile keep their `By:` lines,
which an older reader counts as before.
