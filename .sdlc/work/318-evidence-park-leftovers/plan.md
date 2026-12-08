# Plan

> How 318 is built: the files it touches, the order of its slices, the test each slice owes and
> what a revert wouldn't undo.

## Files to change

- `plugins/factory/scripts/factory.py`: `_through_links()`'s `mark()` walks the path's leading
  parts, shortest first, and marks the first prefix that resolves to the main checkout or under
  it, keeping the rest as written. A prefix whose rest holds `..` is passed over, so a `..` is
  still resolved as today and a path that leaves the checkout through one stays as written.
  "Or under it" keeps today's reading of a link into a folder of the checkout.
- `scripts/factory_records.py`: the same in its copy of `_through_links()`, and `read_park()`
  drops control characters from each `NOTE` line (`CONTROL_RE`, already there).
- `plugins/factory/scripts/parking.py`: `read_park()` drops them from each note the same way.
- Reuse: `CONTROL_RE`, `NOTE_RE` and `CLONE_MARK` as they stand; no new helper.

## Work order

1. **The linked path to an in-checkout symlink.** Test in `tests/test_hand_gate.py` beside 305's:
   a checkout reached through a link, holding `.venv` linked out of it, cites
   `<linked>/.venv/bin/python`. Both copies should give `<path-to-clone>/.venv/bin/python`, as a
   direct citation does. Red, then both `_through_links()` copies, then green, with 305's test
   and the pins.
2. **A park's notes.** Add a `NOTE` line with control characters to `tests/test_modules.py`'s
   299 record, and assert both readers drop them. Red, then both `read_park()`, then green, with
   the readers-alike tests.
3. **The tampered two-line note.** Test in `tests/test_evidence_record.py`: two replies' lines
   in `runs/unrecorded`, one deleted by hand, then a third reply's recorded run. The note stays
   unvouched. It passes as the code stands; check it goes red with `bool(old) and not lines`
   loosened to `bool(old)`, then put the code back.

## Tests

- Outcome 1 (the link): `test_a_linked_path_to_an_in_checkout_symlink_is_marked`.
- Outcome 2 (notes): `test_a_park_s_control_characters_reach_no_reader`, extended.
- Outcome 3 (the note): `test_a_two_line_note_with_one_line_deleted_stays_unvouched`.
- Outcome 4 (the rest as today): the existing 305, placeholder, park and note tests, unchanged.

## Rollback

`git revert` undoes everything here. Nothing is written beyond the repo.
