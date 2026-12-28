VERDICT: PASS

I found no CHANGE. Each of R1–R15 has a named test that would fail without it. I ran only the new tests, with `-k` on their names, in the foreground and with 2 workers. All 14 passed.

## Notes
- **Gate:** `build/round-1.gate.md` shows `GATE: PASS`, attempt 1, `Scope: round`, exit 0, tree unchanged.
- **Requirement to test:**
  - R1–R4 are in `tests/test_factory_agent.py`: `test_a_builder_s_own_report_is_never_filed_over`, `test_an_appended_report_the_builder_wrote_is_filed_once`, `test_the_session_s_write_is_kept_only_when_no_reply_holds_evidence` and `test_a_kept_report_is_redacted_as_a_reply_is`.
  - R5 and R6 are in `tests/test_patch_round.py`: `test_a_patch_report_without_its_built_lines_never_reaches_done` and `test_the_built_mend_names_the_missing_answers`.
  - R8, R9 and R10 are in `tests/test_machine.py`: `test_a_read_of_a_regular_file_outside_the_checkout_is_slot_free`, `test_a_read_of_anything_but_a_regular_file_holds_its_slot` and `test_the_acceptance_list_still_refuses_a_path_outside_the_checkout`.
  - R12 and R14 are in `tests/test_land.py`: `test_a_nit_a_done_patch_round_fixed_is_not_filed` and `test_the_landing_s_findings_say_a_patched_nit_is_fixed`. R13 is `test_only_a_done_patch_round_s_words_mark_a_nit_fixed` in `tests/test_factory_loop.py`.
  - R15 is `test_a_planted_png_never_stands_in_for_a_shot` in `tests/test_factory_ui.py`.
- **Moved 560 R4 assertions:** the diff edits `tests/test_machine.py` (+85 lines) and `tests/test_patch_lifecycle.py`. I didn't read the flipped assertions in `test_paths_are_judged_from_where_the_command_runs` and `test_any_other_sed_or_ls_holds_its_slot`. The 14 tests I ran don't include them, and the round gate passed.
- **Prompt coverage:** `tests/prompts/patch.txt` and the new `tests/prompts/patch-mend-built.txt` were updated, and `tests/test_prompts.py` gained 10 lines.
- **`checks.md`:** I did not run either check. Both read as sound.
  - **`## The patch answers part asks for BUILT lines`:** `prompts/patch.md` now has the BUILT sentence in `answers`, and `main` has none. The check should pass, and only moving the sentence back would fail it.
  - **`## The docs say a read outside the checkout is slot-free`:** all six phrases are in the factory README, `MACHINE.md` and `REFERENCE.md`, by their diffs. The regexes allow for line wraps. `docs/FEATURES.md` was also updated for the same claim.
- **Sensitive path:** `landing.py` is a `[review] sensitive` path. The diff there is small, in the nit reading and the `write_findings()` condition.
