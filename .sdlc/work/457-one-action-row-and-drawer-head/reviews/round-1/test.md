VERDICT: PASS

I read the diff, the spec, the plan, `checks.md`, `decisions.md` and the gate record, and ran no test myself. Every requirement from R1 to R16 has a test that fails without it, and I found no test that can't fail.

## Notes
- **Gate:** Attempt 1 failed with `1 failed, 6299 passed, 68 skipped in 266.91s (0:04:26)`. Attempt 2 is `Verdict: PASS`, `Exit: 0`, and it also ran `claude plugin validate`, which printed `✔ Validation passed`. The tail the record keeps for attempt 2 has no pytest count line, so I can't quote its count. I didn't re-run the gate.
- **Test pass over the diff:** I read the new `tests/test_board.py` tests in the diff.
  - `test_the_row_shows_only_while_the_card_waits_on_you`, `test_each_state_has_its_row` (parametrised over `ROW_STATES`), `test_each_state_has_its_row_from_the_runs_files`, `test_two_needs_keep_the_first_state_and_count_the_rest`, `test_the_path_badge_reads_the_happy_path_or_a_detour`, `test_the_rows_hover_is_one_sentence` and `test_yours_carries_the_detail_problems_and_command` cover R1–R6. They compare exact words, icons, paths and detail, and use real fixtures from `_cards(repo)`.
  - The node tests `test_a_card_draws_its_action_row`, `test_the_yours_section_holds_the_whole_need`, `test_the_drawer_head_follows_the_card`, `test_the_drawer_links_its_github_issue` and `test_a_long_duration_reads_in_days` cover R8 and R11–R15. They assert tree structure, labels, `title` and `data-yours`. They also assert that a card with `yours` null draws no row and that issue ids `014` and `1205` read as `#14` and `#1205`.
  - Quiet-column cases are included for R1: a mend under way, a running patch round, and a landing in flight.
- **Browser tests:** The browser tests `test_the_row_opens_the_drawer_at_yours` and `test_the_yours_command_copies` exist, and `test_cards_collapse_and_expand` was rewritten. I didn't check whether Chromium ran them or skipped them (68 tests were skipped in attempt 1; I didn't see which). The spec's Verification says none should be skipped, so confirm that when you run the browser suite.
- **`checks.md`:** `## Docs name the action row` joins and squeezes the doc's lines before it greps a phrase, so a rewrap can't break it. It uses short tokens for `docs/FEATURES.md`. It should fail on the old docs and pass on the new ones, and it writes nothing. I didn't run it.
- **Decisions:** D1 (hover sentences) and D2 (dropping the number from the drawer title) are builder defaults still open in `decisions.md`. They don't change the tests.
