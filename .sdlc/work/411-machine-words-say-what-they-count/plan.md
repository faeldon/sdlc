# 411 — Plan

> How the change is built: the files it touches, the order of its slices, the tests that prove
> each outcome, and what a revert would not undo.

## Files to change

- `plugins/factory/scripts/factory.py`: `machine_slots()`'s mid-wait fallback branch prints one
  line on stderr (where the first `waiting for …` line goes), reusing the `what` it already
  recomputes with `_slots_text(kind, need)`. The branch runs at most once (`cores` becomes
  `None`), so "once" needs no flag.
- `scripts/sdlc.py`: the `Machine:` line in `status` says `slots by measured fit …`.
- `scripts/board.html`: `machineLine()` says the same.
- `docs/REFERENCE.md`: its two quotes of that line.
- `plugins/factory/README.md`: the free-turn sentence qualified by the default `gate_jobs`, and
  the fallback's announcement told.

## Work order

1. The announced fallback: test, then the print.
2. The Machine words: the two tests in `tests/test_gate_queue.py`, then `sdlc.py` and the board.
3. The docs, each pinned by an acceptance check in `checks.md`.

## Tests

- `tests/test_machine.py::test_a_fallback_mid_wait_is_announced_once`: the fallback is said once,
  with the new slot count, on stderr.
- `tests/test_gate_queue.py::test_status_says_how_each_held_step_was_admitted` and
  `::test_the_board_counts_holds_by_admission`: the slot words in `status` and the board.
- `checks.md`: the README sentence and REFERENCE.md's quotes.

## Rollback

Printed words only: `git revert` undoes all of it. No record or JSON field changes.
