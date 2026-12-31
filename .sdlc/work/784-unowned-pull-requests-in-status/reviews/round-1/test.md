VERDICT: PASS

I mapped each requirement to its test and found none uncovered, so there are no CHANGE findings. The gate's record is green (`build/round-1.gate.md`, `GATE: PASS`, Scope round, exit 0, tree unchanged). I ran no tests myself and none of the `checks.md` sections.

## Notes

- **R1:** `test_the_open_ones_into_the_base_are_listed_in_one_call` was rewritten. `test_a_listing_says_who_wrote_each` is parametrised over the author kinds.
- **R2:** `WAYS` in `test_which_pull_requests_are_a_teammate_s` gains `"from a fork"`, with `_from_a_fork` setting `fork: True`.
- **R3:** `test_a_fork_s_retro_branch_is_no_teammate_s_retrospective` adds a fork pull request on a retro branch. It asserts `others` holds only the repo's own, so it fails if the fork filter is removed.
- **R4:** `test_which_pull_requests_no_change_owns` takes each branch from the repo and from a fork.
- **R5 to R7:** `test_one_that_needs_nobody_yet_is_counted`, `test_each_unowned_pull_request_s_step` (one case per table cell, plus a bot's pull request from a fork) and `test_someone_else_s_words_are_one_cut_line`. The last one checks `\x1b`, `\u202e`, a number given as `"7; rm"` and the branch name in the `status` output and in the board's `state.json`. The `state.json` check runs on the real route.
- **R8 and R9:** `test_status_lists_the_pull_requests_no_change_owns` and `test_the_section_is_left_out_with_none_or_landing_locally`. The existing 536 tests are unchanged apart from the rewritten listing test.
- **R10:** `test_a_listing_that_can_t_be_read_or_was_cut_says_so` is extended. It counts the cut note once in the whole `status` output and checks that a cut listing still shows its unowned pull request.
- **R11:** `test_an_older_listing_still_shows`.
- **R12:** `test_the_new_section_and_triage_s_count_ask_github_no_more`.
- **R13:** `test_the_board_holds_them_apart_from_the_changes`.
- **R14:** `test_the_unowned_section_shows_each_pull_request` (`@needs_node`). It covers a `javascript:` URL giving no link, markup shown as text, the copyable command, the counted line, the hidden states and the position right after `remote`.
- **R15:** `test_intake_counts_the_pull_requests_waiting`. It covers the counts, no second listing within `PR_EVERY`, the count still filled when issues are unavailable, and null for `land = "local"` and for a tracker without `open_proposals`.
- **R16 to R18 (`checks.md`, three sections):**
  - Each section is one `sh` block of `grep -qz` calls over skill, doc and docstring text. Each can fail only if the claim is removed, and none writes to the tree.
  - The patterns use `[[:space:]]+` between words, so a rewrap won't break them.
  - They are not run, per the rules.
