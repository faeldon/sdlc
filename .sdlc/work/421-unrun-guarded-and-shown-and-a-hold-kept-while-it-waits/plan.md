# 421 — Plan

> How the change is built, written after reading the code: the files, the order and the tests.

## Files to change

- `plugins/factory/scripts/factory.py`
  - `WATCHED` (line ~4695): add `UNRUN.as_posix()` beside `runs/unrecorded`, so
    `watched_texts()`/`session_edits()` make a builder's or resolver's change or delete of it a
    `runs/edited.md` stop. Nothing else to change there: both loop over `WATCHED`.
  - `RECORD_GLOBS` (line ~4598), the landing's own-records list (`landing.forged_records()`):
    add `runs/unrun` beside `runs/unrecorded`.
  - New pure `read_unrun(text)`, the `{reply: why}` parse `unrun_replies()` does today, so
    `factory_records.py` can hold a pinned copy.
  - New `ever_vouched(root, folder, record)`: whether the records ledger holds any script row
    (a `sha256` row without `from`) for this change and record. `unrun_replies()` reads a note
    that was ever vouched and is now edited or missing as `UNRUN_CHANGED` (round 2: restore the
    copy `runs/edited.md` names, or ship by hand), and keeps `UNRUN_FORGED` ("remove it") for one
    never vouched; `_note_unrun()` treats such a note as untrusted
    (as an unvouched one), so a later reply's run can't clear the stop by writing a fresh note.
    Reuses `_slot_dir()`, `RECORDS_LEDGER`, the parsing `person_rows()` does.
  - `cmd_start()`: spend an approving hold only when `released.why` holds a reason other than
    still waiting (`only_waiting()`, with its words `STILL_WAITS`, both in `factory.py`: it calls
    the function, and `holding.py` defines no constant).
- `plugins/factory/scripts/holding.py`: `release_state()` words its wait with
  `factory.STILL_WAITS`; its docstring says a hold only still waiting is never spent.
- `scripts/factory_records.py`: copies `UNRUN`, `UNRUN_FORGED`, `UNRUN_CHANGED` (pinned by name in
  `test_every_shared_name_is_the_factorys`), `read_unrun()` and `ever_vouched_in()` (pinned to
  `ever_vouched()`); `card_reading()` takes the records ledger's path and shows each reply a note
  lists as `UNRUN`, adding the problem `verdicts` gives: `UNRUN_CHANGED` for a note once vouched
  and now edited or gone, `UNRUN_FORGED` for one never vouched.
- `scripts/board.py`: pass the ledger path (`sdlc._ledger_dir(home)`) to `card_reading()`.
  `status` shows no round counts (it reads `reading()`, not `card_reading()`), so the board is the
  one place a round's verdicts are shown.
- `scripts/board.html`: a muted `.chip.UNRUN` style.
- `plugins/factory/skills/build/SKILL.md` Step 0 and `plugins/factory/README.md`: which `start`
  readings write, and that a hold only still waiting is left unspent (the skill then waits with
  `hold --wait`, asking nothing). The README's records table and `AGENTS.md` name `runs/unrun`
  among the watched files.

## Work order

1. **runs/unrun watched and listed.** Test: a builder session that deletes, or edits, `runs/unrun`
   is a `runs/edited.md` stop; `runs/unrun` is in `RECORD_GLOBS`. Then the code.
2. **A vouched note gone is forged.** Test: a vouched `runs/unrun` deleted reads `UNRUN_FORGED` in
   `verdicts`, and a later reply's note doesn't clear it. Then `ever_vouched()`.
3. **The board shows unrun.** Test: `card_reading()` on a round whose reply the vouched note lists
   gives `UNRUN`, not `PASS`; an unvouched note adds the problem; `read_unrun()` is the factory's
   (pinned in `tests/test_modules.py`). Then the code, board.py, board.html.
4. **A hold still waiting stays unspent.** Test: `start` on an approving hold whose only reason is
   `still waits on` leaves `runs/held.md` byte for byte, no `voided`; a hold still waiting beside
   another reason (a changed run) is still spent. Then `cmd_start()`, the skill and README.

## Tests

- `tests/test_unrun.py`: slices 1 and 2 (the intent's "a deleted or edited `runs/unrun` stops the
  run"), and 3's board reading.
- `tests/test_modules.py`: `read_unrun()` copies agree.
- `tests/test_holding.py`: slice 4; the existing `still waiting` release case keeps its `why`.

## Rollback

Nothing outside git: no data written, nothing published. `git revert` undoes it.
