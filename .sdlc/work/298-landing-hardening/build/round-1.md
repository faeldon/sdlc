All 14 requirements are built, test first, and the work is uncommitted in the worktree. Run unpiped, the six test files the spec names pass (515 passed, 1 skipped), and so do the portable tests in `test_land.py` and `test_train.py` (104 passed, 1 skipped). Every new test failed for the expected reason before its fix.

I also ran the full gate through `factory.py check 298`. It reached its final validate step, but I piped it through `tail`, so its exit code isn't evidence and I don't cite it. `build/round-1.gate.md` has the real result.

**Plan.** I wrote `plan.md` (files, vertical slices, a test per requirement, rollback) and updated it twice for things found while building:
- `_stray()` and `_sed_backups()` now take the status listing instead of `root`. `resolve --continue` is their only caller.
- The symlink test turns off git's `rerere` in its own repo. This machine's global `rerere.enabled=true` puts the earlier resolution back by itself, which would hide whether the replay wrote anything.

**What changed**
- **Wrapped recovery line (R1, R2):** `read_recover()` takes the backticks off each line, and the line after it, before matching. A line that still doesn't read is quoted with its backticks, as the approver wrote it.
- **Brace cap (R9):** `recover_subjects()` returns None once a subject would name more than 256 paths, counted across all its pieces.
- **Fix list (R3, R7):** `land-fix --ask` records the list in the ledger before writing it, and writes no list if it can't. `--commit` treats a list the ledger doesn't vouch for as no list, so every untracked file is refused as a stray. `_ship_args()` now gets its list from `_untracked_outside()`, which works through a symlinked worktree path.
- **Unrecorded note (R4–R6):**
  - Each version of `runs/unrecorded` is recorded in the ledger before it is written, and still written if that fails.
  - `unrecorded()` now takes `root`. A note the ledger doesn't vouch for always stops the reply: with the reply's own line if it has one, otherwise "runs/unrecorded isn't a record the script wrote: remove it, then rerun".
  - The note is in `RECORD_GLOBS` and `WATCHED`, so a builder or resolver session that changes it is stopped.
- **`resolve --continue` (R8, R10, R12):** In a train, the conflict-marker refusal now names `factory.py resolve <n> --continue` or ejecting the change. Its wording outside a train is unchanged. The suggested `rm --` quotes each path with `shlex.join`, and `git status` is read once, before anything is staged.
- **Replay (R11):** The train now stores each side's mode with its blob ids. `_replay()` writes nothing if a path is a symlink on either side or in the worktree, or if its entry has no modes (a train state from before this change).
- **Grep wording (R13):** the refusal now reads "makes grep (ugrep) run a program, write a file or read options from one".
- **Docs:** the factory README's folder table, the AGENTS.md sentence on `runs/edited.md`, and the affected docstrings and comments.

**Two places I went beyond the spec's letter:**
- **R5 versus R4:** keeping the existing `test_a_failed_record_files_the_reply_and_is_named` unchanged meant an unvouched note that holds the reply's own line shows that line's reason, not the generic one. It is still a stop either way, never a pass.
- **R14 versus R11:** I had to edit two existing tests, which R14 doesn't list. The `_stages()` helper in `test_train.py` now reads modes too, and `test_a_stack_conflict_keeps_its_stages_and_records_its_resolution` unpacks `[:2]`. Both follow from R11's new entry shape.

**Tests added:**
- `tests/test_land.py`:
  - `test_a_recover_line_in_backticks_counts_as_written` (R1)
  - `test_a_wrapped_recover_line_ends_the_item_above_and_is_quoted_as_written` (R2)
  - `test_a_recover_subject_with_too_many_brace_paths_is_none` (R9, portable)
  - `test_a_fix_reads_an_untracked_list_it_didnt_write_as_none` (R3)
  - `test_ship_args_and_the_fix_share_one_untracked_list` (R7)
- `tests/test_evidence_record.py`:
  - `test_an_unrecorded_note_with_a_line_deleted_is_a_stop` (R4)
  - `test_a_note_the_script_rewrote_is_still_read` (R5)
- `tests/test_factory_edits.py`:
  - `test_a_builder_that_deletes_an_unrecorded_line_is_stopped` (R6)
- `tests/test_train.py`:
  - the rewritten assertion in `test_a_train_stop_has_a_plain_line_over_its_raw_text` (R8)
  - `test_a_sed_backup_refusal_quotes_each_path` (R10)
  - `test_conflict_stages_keep_each_sides_mode` (R11)
  - `test_a_replay_never_writes_through_a_symlink`, run three ways (R11)
  - `test_resolve_continue_reads_status_once` (R12)
  - the `--config` assertion in `test_read_only_command` (R13)

Nothing was added to `notes.md`.

- UNTESTABLE: none

No `- DECISION:` lines this round. The spec leaves the person three questions: whether to put `runs/unrecorded` in `WATCHED`, the 256-path cap, and what happens to an unvouched file left by a change already in flight. I built them as the spec says.

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_land.py tests/test_train.py tests/test_evidence_record.py tests/test_factory_edits.py tests/test_modules.py tests/test_records_ledger.py
$ uv run --group dev pytest -q -m portable tests/test_land.py tests/test_train.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
