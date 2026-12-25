# 574 — Plan

> Tier 1, written because the Approach touches the pool, two callers, two docs and the tests.

## Files to change

- `plugins/factory/scripts/machine_pool.py`: `machine_slots()` takes a keyword `done` (a dict the
  caller sets `done["ran"] = True` on inside the block); at both yield sites the block's
  normal exit is noted (`ended = True` after the `yield`), so a body that raised never counts.
  `_use_end()` takes `ran: bool`: with it, a block under `HISTORY_MIN_WALL` (and over 0 s, so the
  division holds) adds its `MACHINE_HISTORY` row; without it, the floor holds as today.
- `plugins/factory/scripts/factory.py`: `accept_ran(found)`, pure, beside `_accept_attempt()`:
  true only when `sdlc.py accept`'s JSON has checks, no problems, and every check gave an exit
  (`exit` not None, not `timed_out`). `cmd_accept()` passes `done` and sets it when the attempt
  was recorded and `accept_ran()` holds. The `HISTORY_MIN_WALL` comment says the exception.
- `plugins/factory/scripts/landing.py`: `cmd_precheck()` the same. Its held branch never takes
  slots, so a held precheck writes nothing already.
- Docs restating the floor: `docs/REFERENCE.md` (*measured fit*), `plugins/factory/README.md`,
  `machine_pool.py`'s module docstring.

Reused: `_use_end()`'s row shape and `_append_history()`, `measured_cores()`, `fit_weight()`.

## Work order

1. Pool: `done`/`ran` through `machine_slots()` and `_use_end()`, tested on the pool alone.
2. Callers: `accept_ran()`, `cmd_accept()` and `cmd_precheck()` setting the mark, tested end to
   end through the steps' stand-in `sdlc.py`, then five runs read by `measured_cores()`.
3. Docs.

## Tests (`tests/test_machine.py`)

- `test_a_short_block_that_ran_adds_its_history_row`: `_use_end(ran=True)` under the floor
  adds a row; `ran=False` adds none (outcome 1, 2).
- `test_a_marked_block_that_raised_adds_no_history_row`: through `machine_slots()`, a marked
  short block adds its row, an unmarked one and a marked one that raised add none (outcome 1, 2).
- `test_accept_ran_only_when_every_check_gave_an_exit`: the predicate's cases (outcome 1).
- `test_short_accepts_that_ran_teach_the_history`: `accept` and `precheck` with every check run
  add a row each; one with a timed-out check adds none; five rows make `measured_cores()` read
  and `fit_weight()` give 1 slot, below the fixed weight (outcome 1, 3).
- The existing 375 tests stay green: unmarked short blocks still add nothing.

## Rollback

Only history rows in the git common dir's `sdlc-factory-machine-history.jsonl`, a measure that
`git revert` leaves; they age out at `HISTORY_ROWS` a key, or the file can be deleted.
