VERDICT: PASS

Every requirement, R1 to R16, has a test or check that would fail without it. I found no test that can't fail.

## Notes

**Requirement to test map** (all in `tests/test_register_move.py` unless noted):
- R1: `test_the_check_lists_every_entry_and_writes_nothing`. It asserts there are no fake-GitHub writes, no `REGISTER_SENDS` file, `HEAD` and `git status` unchanged, and all four entries listed with their `action`.
- R2: `test_the_preview_says_where_entries_go_and_who_reads_them`. It covers `o/r`, "everyone, if it is public", the local notes staying local, and the cut at `PREVIEW_LINES` with a `--check` pointer.
- R3: `test_a_refused_move_writes_nothing`, eight parameters. Each runs both the check and an approved run, and asserts no writes, `HEAD` and `git status` unchanged, and no `REGISTER_SENDS` file.
- R4: `test_a_key_from_another_register_is_refused`.
- R5: `test_a_move_files_every_entry_and_commits_once`.
- R6: `test_entries_after_a_move_read_as_the_file_did`.
- R7: `test_a_claimed_entry_stays_claimed_after_a_move` and `test_next_entry_never_reuses_a_moved_id`.
- R8: `test_a_move_never_renames_an_entry`. It injects a second comment mid-run and asserts a refusal naming both comments, with no commit and no rename.
- R9: `test_a_stopped_move_finishes_on_a_rerun_filing_nothing_twice` (3 stop points) and `test_a_rerun_from_another_clone_files_nothing_twice` (2).
- R10: `test_the_config_edit_keeps_every_other_byte` and `test_a_config_edit_that_would_say_more_is_refused`. Both are marked `portable`.
- R11: `test_a_move_with_no_entries_only_sets_the_key`, for no file and an empty file.
- R12: `test_a_move_is_proposed_on_its_own_branch`, `test_a_merged_move_finishes_with_no_commit` and `test_a_proposed_move_follows_the_register_on_its_base`. The last one covers an entry gained, changed and lost on the base, the retirement comment naming the commit, and the commit remade on the newer tip. `tests/test_record_lifecycle.py` was also changed for the new table.
- R13: `test_no_leftover_is_named_after_a_move`, and `test_a_leftover_file_is_named`, which now asserts the way on and the absence of `2026-12-24-21`.
- R14: `test_local_notes_stay_and_are_read_after_a_move`. It checks that no call or body holds `<!-- sdlc:notes:` and that the notes still print.
- R15 and R16: the two sections of `checks.md`.

**The two `checks.md` sections.**
- I expect *Setup asks the move's question* to exit 0. I confirmed by plain grep, without running the check, that `register.md` has the `--approved <approves>` line and `SKILL.md` has the `register *)` rule.
- I expect *The docs name the move* to exit 0 too. I grepped two of its phrases ("stay local: the move posts none" in `docs/REFERENCE.md`, "sets the backend and removes" in `AGENTS.md`) and each is present.
- Both sections squeeze whitespace before they grep, so a rewrap of the prose won't break them. Removing the wording or the rule would make them fail, and neither modifies the tree.

**Gate and tests.**
- The gate record `build/round-1.gate.md` shows two attempts, both PASS (`./check.sh --round --remote`, `Scope: round`, exit 0). Attempt 2 ran on the round remote.
- I ran `SDLC_CPUS=2 uv run --group dev pytest tests/test_register_move.py -q -n 2`. The result was 34 passed.

- NIT: tests/test_register_move.py:~100: the R3 refusal for "main checkout has uncommitted changes" is exercised through `.gitignore` only, and a staged-only or untracked-file variant isn't covered {tests S low}
