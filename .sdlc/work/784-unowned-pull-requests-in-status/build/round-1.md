I built all 18 requirements, test first. The full gate passed, so the round's gate is recorded from that run. Nothing is committed and the tree is the one I built.

# Build report: 784, round 1

## Slices built
1. **The listing (R1).** `trackers/github.py` gains `listed_of()`. `open_proposals()` now lists forks too, marked `fork`, and each entry also gives `author`, `bot`, `draft`, `review_required` and `auto_method`. It is still one `gh pr list` call; `PR_LISTED` gains `author,isDraft`.
2. **Forks are never a change (R2, R3).** `remote_proposals()` and `land_record._say_others()` both skip an entry marked `fork`.
3. **Which ones no change owns (R4–R7, R11).** `sdlc.unowned_proposals()` returns `{listed, quiet}` and calls no git or tracker. Its helpers are `_owned_branch()`, `_stopped()`, `_auto_on()`, `_quiet_reason()` and `_unowned_step()`, plus `_plain_words()` to clean other people's text. The spec named that last one `_shown_text`, but that name is already used in `sdlc.py`, so it has a new name.
4. **Status (R8, R10).** `cmd_status()` sets `a["unowned"]`, and `_unowned_lines()` prints `■ Pull requests no change owns` right after On the remote, with the count line. `QUIET_WORDS` holds that line's words.
5. **Board (R13, R14).** `state()` gains `unowned`. `board.html` gains `unownedSection()` and a `<section id="unowned">` after `remote`, redrawn only when its data changes, and its copy button works.
6. **Intake (R12, R15).** `intake_pulls()` fills `intake`'s `pull_requests` (`{yours, listed, quiet, note}`) through `pr_reading.for_status(home, cfg, [])`.
   - R12's test found a real bug the spec missed. `intake` saves the cache holding only the listing, which dropped status's cached readings of shipped changes, so the next `status` asked GitHub again.
   - The fix in `for_status()` keeps each cached reading that close's record still names.
   - `test_proposal_lifecycle.py`'s `PASSES_ON` now lists `pr_reading.for_status` for that read of the record.
7. **Skills and docs (R16–R18).** The triage skill has a Step 0 paragraph and a Step 6 paragraph. The status skill has a section paragraph, and a sentence in pick 5 after `Unpushed`, so the picks keep their numbers. I also updated REFERENCE.md, CONTRIBUTING.md (*Writing a tracker*), FEATURES.md, and the docstrings of `pr_reading.py` and `board.py`. `checks.md` has three sections for these.

## Each requirement's broken run
- **R1:** I set `"fork": False` and dropped the `[bot]` rule. The listing test failed on `[False, False, False] == [False, True, False]` and the `bot login` case failed on `('drafts-ci[bot]', False)`.
- **R2:** I made `remote_proposals()` skip on `forkX` instead of `fork`. `test_which_pull_requests_are_a_teammate_s[from a fork]` failed on its assertion.
- **R3:** The same break in `_say_others()` made `test_a_fork_s_retro_branch_is_no_teammate_s_retrospective` fail, with `[9000, 1000] == [1000]`.
- **R4:** I removed the fork early-return in `_owned_branch()`. All five owned-branch cases from a fork failed, with `[] == [7]`.
- **R5:** I made `reviewed` always true. The case `auto-merge waiting on a required review` failed, counted as merging instead of listed.
- **R6:** I broke the bot's stopped row (`by == "botX"`). The `stopped, bot` case failed on its tuple.
- **R7:** I dropped the `isprintable()` filter. The cut-line test failed, with `\x1b` and `\u202e` reaching status's line.
- **R8:** I sorted by number alone. `test_status_lists_the_pull_requests_no_change_owns` failed on the line order.
  - I also made `_unowned_lines()` print with nothing to show. Both cases of `test_the_section_is_left_out_with_none_or_landing_locally` failed.
- **R9:** I dropped the link from On the remote's line. The existing `test_status_shows_each_on_the_remote` failed.
- **R10:** I made `unowned_proposals()` return nothing for a cut listing. The extended cut-listing test failed with `['0']`.
- **R11:** I made `_auto_on()` ignore `auto_merge` when `auto_method` is missing. `test_an_older_listing_still_shows` failed.
- **R12:** I undid the keep-line in `for_status()`. The R12 test failed on a second `pr view`; it had also failed this way before the fix.
- **R13:** I gave the board `unowned_proposals(None)`. `test_the_board_holds_them_apart_from_the_changes` failed.
- **R14:** I took out the board link's `https://` check. The board test failed because a `javascript:` link was drawn.
- **R15:** I counted every listed one as `yours`. The intake test failed with `yours: 2 != 1`.
- **R16, R17, R18:** These are proved by the `checks.md` sections (*Triage counts the pull requests waiting*, *Status reads the pull requests no change owns*, *The docs name the pull requests no change owns*), so they had no broken run.

## Tests added
- **`tests/test_pr_reading.py`:**
  - the rewritten `test_the_open_ones_into_the_base_are_listed_in_one_call`
  - `test_a_listing_says_who_wrote_each` (4 cases)
  - the WAYS row `from a fork`
  - `test_which_pull_requests_no_change_owns` (12 cases, portable)
  - `test_one_that_needs_nobody_yet_is_counted` (11 cases, portable)
  - `test_each_unowned_pull_request_s_step` (12 cases, portable)
  - `test_an_older_listing_still_shows` (portable)
  - `test_status_lists_the_pull_requests_no_change_owns`
  - `test_the_section_is_left_out_with_none_or_landing_locally` (2 cases)
  - `test_someone_else_s_words_are_one_cut_line`
  - `test_the_board_holds_them_apart_from_the_changes`
  - `test_the_new_section_and_triage_s_count_ask_github_no_more`
  - the extended cut-listing test
- **`tests/test_record_pull_request.py`:** `test_a_fork_s_retro_branch_is_no_teammate_s_retrospective`
- **`tests/test_intake.py`:** `test_intake_counts_the_pull_requests_waiting`
- **`tests/test_board.py`:** `test_the_unowned_section_shows_each_pull_request` (needs node)

`plan.md` stays an unfilled scaffold; this build wrote no plan, which a factory build may leave out. `notes.md` has nothing left in it. No `- SKIP REVIEW:` line, because the diff changes status, the board and intake, and it touches `scripts/trackers/`, which is a sensitive path.

- DECISION: [default: spec] `intake`'s `pull_requests.quiet` is the total count as a single number, not split by reason. Going ahead with the total unless told otherwise.
  - OPTION: one number — triage only says how many wait and points at status; a smaller JSON
  - OPTION: `{merging, running, draft}` as the board gets it — more detail that triage never reports
  - WHY: R15 says "the counts", and R16's report uses only `yours` and `note`
- DECISION: [default: spec] `pr_reading.for_status()` keeps a cached reading of a change it wasn't asked about while close's record still names it, so `intake`'s cache write no longer drops `status`'s readings. Going ahead unless told otherwise.
  - OPTION: keep while the record names it — R12 holds; the cache stays bounded by close's record
  - OPTION: keep everything already cached — simpler; the cache grows with every change that ever had a pull request
  - OPTION: give `intake` the shipped changes' names too — no new rule in `pr_reading`; `intake` would have to run `analyze()`
  - WHY: without it, R12's own test shows a second `pr view` after `intake`
- UNTESTABLE: none

## Evidence

- The named tests above were run red first, then green, then red with each break, then green again after the restore.
- `uv run --group dev pytest -q tests/test_pr_reading.py tests/test_record_pull_request.py tests/test_intake.py tests/test_modules.py tests/test_feature_map.py tests/test_skills.py`: 1351 passed and 1 failed (`test_no_doc_uses_a_retired_phrasing`, on "its checks" in REFERENCE.md). I reworded that line.
- `uv run --group dev pytest -q tests/test_proposal_lifecycle.py tests/test_registry.py tests/test_feature_map.py`: 60 passed, after the `PASSES_ON` line and moving `intake_pulls()` above `cmd_intake()`.
- `uv run --quiet --script scripts/sdlc.py accept 784`: all three checks `"passed": true`, `"warnings": []`. An earlier run warned about phrase greps, and I rewrote those as `grep -qzE`.
- `factory.py check 784`, first run: red on `test_no_reader_of_the_state_is_left_out` and `test_each_command_sits_beside_its_handler[sdlc]`, both now fixed.
- `factory.py check 784`, second run: green, ending with "✔ Validation passed".
- `factory.py check 784`, after the R9 proof was restored: "this code already passed an earlier check … nothing ran".
- The remote gate warned that the gate mirror's Actions budget runs out on 2026-12-31, and that $5 more would carry it to the 2027-01-01 reset.
- `git grep -n "dangling_unread|open_changes|remote_note|remote_changes|PR_LISTED|isCrossRepository|■ On the remote"` over `docs`, `README.md` and `skills`: the only places restating these lists are REFERENCE.md's intake paragraph and its *Landing through a pull request*, FEATURES.md, and the two skills. All are updated.
