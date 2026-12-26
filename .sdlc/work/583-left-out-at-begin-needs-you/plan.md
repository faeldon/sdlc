# Plan

> A Tier 1 change whose Approach touches more than a couple of files: the files, the order, the
> tests, and what `git revert` wouldn't undo.

## Files to change

- `scripts/run_records.py`: one constant, `BEGIN_AFTER = "begin"`, the `AFTER:` a stop that
  `train --begin` recorded names. `AFTER_RE` (`[a-z]+`) already reads it, so the record's shape is
  unchanged; `train --begin` itself wouldn't match, and widening the regex would touch every reader
  of `AFTER:`, pauses included.
- `plugins/factory/scripts/factory.py`: `_record_land()` takes an `after` override, since the step
  a left-out change's old record names is the earlier landing's (555's `recheck`), not where this
  one stopped.
- `plugins/factory/scripts/train.py`: `_train_begin()`, for each change in `left`, after the state
  is written: `factory._record_land(tree, folder, "eject", [<reason>: <way on>], after=BEGIN_AFTER)`
  and `_record_ejection(folder, "refusal", state["began"])`, a row that can't be written reported
  under the output's `problems`. Reused: `_record_land()`, `_record_ejection()`, the left-out
  reason `_bring_up_behind()` already composes. No `_amend_record()`: begin commits nothing for a
  change it leaves out (the intent's constraint).
- `scripts/sdlc.py`: `needs_of()` words begin's stop from its first problem:
  `landing stopped at begin: <reason>: <way on>`, its commas made `;`, since `status` joins a
  change's needs with one. Every other stop keeps its words.
- Docs: `docs/REFERENCE.md` (the Needs you list) and `plugins/factory/README.md` (the far-behind
  paragraph and the `runs/ejections.jsonl` row).

## Work order

1. Begin records the stop and the ejection row (`tests/test_land.py`).
2. `needs_of()` words begin's stop from its problem (`tests/test_sdlc.py`), and the board and
   `status` put it under Needs you at `test` and `shipped`, loop running or not, and drop it once a
   later step is recorded (`tests/test_board.py`).

## Tests

- `test_a_change_left_out_at_begin_records_its_stop` (test_land.py): begin's record reads as a
  stop after `begin`, its problem naming the reason and `/sdlc:ship <NNN>` and
  `/sdlc-factory:land <NNN>`; one ejections row, cause `refusal`, train the train's `began`.
- `test_a_stop_at_begin_names_its_way_on` (test_sdlc.py): the need's wording.
- `test_a_change_left_out_at_begin_needs_you` (test_board.py): column and status placement, with
  the run lock held, at both stages; gone after a `stack` step is recorded.

## Rollback

Nothing outside git: the records begin writes are in the change's own `runs/`, uncommitted.
