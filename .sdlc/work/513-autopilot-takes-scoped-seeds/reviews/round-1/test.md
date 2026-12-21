VERDICT: PASS

Every requirement from R1 to R16 has a named test that would fail without it. R17 is covered by checks. I did not run the gate, any test or any check. The gate record is `build/round-1.gate.md`.

## Notes
- **R1–R4:** each has its own test: `test_an_unnamed_unranked_seed_stays_out`, `test_a_run_takes_an_unranked_seed_only_from_its_ranking`, `test_a_ranking_orders_the_candidates` and `test_a_theme_goal_keeps_a_named_unranked_seed`. `test_candidates_are_the_ready_group_within_bounds` no longer says "never decide", as the spec asked.
- **R5–R6:** `test_the_ranking_reads_in_several_shapes` is parametrized over the shapes. `RANKING_PROBLEMS` has one case for each of the eight problems, and each asserts the one fix-it line.
- **R7–R9:** these have `test_the_preview_shows_the_ranking`, `test_the_preview_asks_nothing_without_a_needed_ranking` and `test_the_question_offers_a_change_of_ranking`. The diff also touches `test_autopilot_preview_writes_nothing`.
- **R10–R11:** the new rows are in `test_autopilot_begin_refusals`, and the diff holds the "ranking changed since the preview" message. `test_begin_fixes_the_ranking_and_removes_its_file` covers R11.
- **R12–R15:** the brief, the order check, the register staying byte for byte and the summary each have a test. R12's test is `test_the_wave_brief_gives_the_approved_order`, and R13's is `test_the_planner_keeps_the_approved_order`. R14's is `test_a_ranked_run_leaves_the_register_as_it_was`, and R15's is `test_the_summary_lists_the_ranking`.
- **R16:** `test_the_skill_drafts_the_ranking_the_script_reads` covers it.
- **Checks (R17):** I judged each section by reading it; I ran none.
  - **`planner-reads-the-ranking`:** it squeezes the file's whitespace before grepping three short phrases. I expect it to pass, and it fails only if the paragraph is taken out.
  - **`readme-autopilot-takes-named-seeds`:** it squeezes the file's whitespace, then greps four tokens. I expect it to pass, and it fails only if the README edit is reverted.
  - **`agents-md-ninth-write`:** it squeezes the file's whitespace, then greps three tokens. I expect it to pass, and it fails only if the AGENTS.md edit is reverted.
  - All three leave the tree unchanged.
- **Gate:** `GATE: PASS`, scope `round`, command `./check.sh --round`, exit 0, 270.7 s. The record doesn't show a per-test count in the lines I read.
