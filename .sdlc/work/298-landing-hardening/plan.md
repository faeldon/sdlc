---
id: 298
slug: landing-hardening
kind: plan
created: 2026-12-07
updated: 2026-12-07
---

# 298 — The landing reads a wrapped recovery line, vouches the records it trusts, and closes five small gaps · plan

> Written by the builder after reading `landing.py`, `evidence.py`, `factory.py`'s ledger and
> `WATCHED`, and the tests that pin each: what changes, in what order, and what proves it.

## Files to change

- `plugins/factory/scripts/landing.py`
  - `read_recover()`: each line and the look-ahead go through `factory.unwrapped()` before
    `RECOVER_START`/`RECOVER_RE` (R1, R2); `unread` keeps the line as written.
  - `recover_subjects()`: `RECOVER_PATHS_MAX = 256`, None past it (R9).
  - `_ship_args()`: calls `_untracked_outside()` (R7); `_untracked_outside()` takes the folder's
    prefix from resolved paths.
  - `cmd_land_fix()`: `--ask` vouches the list before writing it (`factory._vouch()`, OSError →
    no list); `--commit` reads it only while `factory.vouched()` (R3).
  - `_conflict_stages()` keeps each side's mode; `_write_resolution()` unpacks `ids[:2]`;
    `_replay()` refuses a symlink mode, a symlink in the worktree, or an entry with no modes (R11).
  - `cmd_resolve()` `--continue`: one `_status_entries()` read passed to `staged_gone`, `_stray()`
    and `_sed_backups()` (R12, both helpers take `entries`); the marker refusal's plain line names
    `factory.py resolve` in a train (R8); the sed backup's `rm --` uses `shlex.join` (R10).
  - The read-only check's grep refusal wording (R13).
- `plugins/factory/scripts/evidence.py`: `_note_unrecorded()` vouches each version before writing
  it, writing it unvouched when the vouch fails; `unrecorded()` takes `root` and reads a present,
  unvouched note as a stop (R4, R5); module docstring and `UNRECORDED`'s comment.
- `plugins/factory/scripts/factory.py`: `RECORD_GLOBS` gains `build/land-*.untracked` and
  `runs/unrecorded` (R3, R4); `WATCHED` gains `runs/unrecorded` (R6); the ledger's and
  `WATCHED`'s comments.
- Tests: `tests/test_land.py` (R1, R2, R3, R7, R9), `tests/test_train.py` (R8's rewritten
  assertion, R10, R11, R12, R13; `_stages()` reads modes too, see below),
  `tests/test_evidence_record.py` (R4, R5), `tests/test_factory_edits.py` (R6).
- Docs: `plugins/factory/README.md`'s folder table (`runs/edited.md` row, new rows for
  `build/land-<n>.untracked` and `runs/unrecorded`); AGENTS.md's factory paragraph
  (`runs/edited.md` sentence names `runs/unrecorded`).

Reused, not re-derived: `factory.unwrapped()`, `factory._vouch()`/`vouched()`,
`_untracked_outside()`, `_status_entries()`, `session_edits()`'s copy-and-record path.

## Work order

1. **Wrapped RECOVER (R1, R2).** Tests first, then `read_recover()`.
2. **Brace cap (R9).** Unit test, then the cap.
3. **Untracked list vouched (R3) and one list (R7).** Tests, then `cmd_land_fix()`,
   `RECORD_GLOBS`, `_ship_args()`/`_untracked_outside()`.
4. **The unrecorded note (R4, R5, R6).** Tests, then `evidence.py`, `RECORD_GLOBS`, `WATCHED`.
5. **Resolve --continue (R8, R10, R12).** Rewrite R8's assertion, add R10, R12 tests, then the
   code.
6. **Replay and symlinks (R11).** Tests, then `_conflict_stages()`/`_replay()`/
   `_write_resolution()`.
7. **Grep wording (R13).** Assertion, then the f-string.
8. **Docs.** README rows, AGENTS.md sentence, docstrings.

Each step leaves the tree green on its own tests.

## Tests

- R1: `test_a_recover_line_in_backticks_counts_as_written` (test_land.py): both wrapped shapes read
  as the bare one; `land-check` keeps the change; `How to recover:` holds no wrapping backticks.
- R2: `test_a_wrapped_recover_line_ends_the_item_above_and_is_quoted_as_written` (test_land.py).
- R3: `test_a_fix_reads_an_untracked_list_it_didnt_write_as_none` (test_land.py).
- R4: `test_an_unrecorded_note_with_a_line_deleted_is_a_stop` (test_evidence_record.py).
- R5: `test_a_failed_record_files_the_reply_and_is_named` unchanged, plus
  `test_a_note_the_script_rewrote_is_still_read`. To keep the first unchanged, an unvouched note
  that holds the reply's own line is read as that line's stop (its words); one without it is
  "runs/unrecorded isn't a record the script wrote". Either way a stop, never a pass.
  Round 1: `_note_unrecorded()` leaves a note the ledger doesn't vouch for unvouched when it
  rewrites it, unless every line it held was the recorded reply's own (a failed vouch), so a
  tampered note stays a stop after another reply's run
  (`test_a_tampered_note_stays_a_stop_after_another_replys_run`).
- R6: `test_a_builder_that_deletes_an_unrecorded_line_is_stopped` (test_factory_edits.py).
- R7: `test_ship_args_and_the_fix_share_one_untracked_list` (test_land.py).
- R8: the train refusal test's plain-line assertion rewritten (test_train.py).
- Round 1 added `test_a_fix_list_that_cant_be_vouched_is_never_written` (R3, test_land.py),
  `test_conflict_markers_outside_a_train_keep_their_words` (R8, test_land.py) and
  `test_resolve_continue_refuses_when_status_cant_be_read` (R12, test_train.py).
- R9: `test_a_recover_subject_with_too_many_brace_paths_is_none` (test_land.py, portable).
- R10: `test_a_sed_backup_refusal_quotes_each_path` (test_train.py, a backup named with a space).
- R11: `test_conflict_stages_keep_each_sides_mode`, `test_a_replay_never_writes_through_a_symlink`
  (test_train.py). The existing `_stages()` helper reads the modes too, so
  `test_a_stack_conflict_keeps_its_stages_and_records_its_resolution` still compares the kept
  entry with git's whole; its `ours, theirs` unpack takes `[:2]`. That is a needed edit to an
  existing test the spec's R14 doesn't list: the entry's shape is R11's.
  The symlink test turns `rerere` off in its repo: a machine whose global git config enables it
  would put the earlier resolution back itself, and "nothing written" couldn't be told.
- R12: `test_resolve_continue_reads_status_once` (test_train.py). `_stray()` and
  `_sed_backups()` now take the listing (`entries`) rather than `root`; their one caller is
  `--continue`.
- R13: an assertion in `test_read_only_command` (test_train.py).
- R14: the gate (`./check.sh`).

## Rollback

`git revert` undoes it all. Not undone: ledger lines appended for `build/land-<k>.untracked` and
`runs/unrecorded` (harmless: a ledger line only vouches); train states written with four-element
`conflict` entries read fine by the old code (it compares `parts[:2]` against the whole entry, so
an old script simply never replays them, the fail-safe way).
