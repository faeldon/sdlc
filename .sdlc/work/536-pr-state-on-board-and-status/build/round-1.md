R1–R12 and R19–R21 are built and green. R13–R18 and the `checks.md` section for R22 are not built. They need 535-checkout-from-remote, which hasn't landed, so I stopped there. The tree works as it stands, and nothing is committed.

- DECISION: [blocking: scope] Wait for 535-checkout-from-remote before building R13–R18? Recommend waiting: the spec says this change can't be built before 535 lands, and 535 is still being built, uncommitted, in its own worktree.
  - OPTION: wait for 535 — name it on `depends_on:`, bring the new base into this branch once it closes, then resume me for slices 5 and 6; the finished part waits too, and may conflict with 532, 533 and 535, which edit nearby code
  - OPTION: drop R13–R18 from this change and give them their own — people see their own pull requests' state sooner; teammates' pull requests wait for a later change, and R9, R12 and R22 need rewording because they mention the listing
  - WHY: `sdlc.py checkout`, `status`'s `■ On the remote` section and the rule for what the base has already closed all belong to 535, so building them here would make a second copy to throw away

## What was built

1. **Tracker:** `proposal()` now also says whether a pull request is approved, has changes requested or is behind, and takes a timeout. `open_proposals()` lists the open ones. Both use one mapping function.
2. **Words:** `proposal_said()` takes a reading of what GitHub says now. It lists every fact and names one step.
3. **`status`:** the new `scripts/pr_reading.py` keeps the cache, the five-minute interval and the shared ten-second limit.
4. **Board:** one background thread refreshes the reading in memory, and the board uses `status`'s cache when that is newer. The docs and module lists are updated to match.

Two behaviours the spec doesn't spell out:
- The board also shows `(not read yet)` after close's words until its first reading is in.
- A cached reading dated in the future is ignored. Otherwise it would always look newest, and every poll would ask GitHub again.

## Tests

The run over every test file this change touches or rests on gave 2437 passed and 88 skipped. The new tests are in `tests/test_pr_reading.py`. For each requirement, this is what I broke and which test went red:

- **R1:** the word for running checks; `test_both_places_say_what_github_says`, its checks-running row.
- **R2:** the conflict step; `test_every_fact_is_listed_and_one_step_named`.
- **R3:** the guard for what only close knows; `test_what_only_close_knows_still_shows`.
- **R4:** the interval; `test_status_asks_once_an_interval`.
- **R5:** keeping a failed reading; `test_a_failed_reading_is_said_and_kept`, all four rows.
- **R6:** the shared limit; `test_every_read_of_a_run_shares_one_limit`.
- **R7:** the comparison with close's own reading; `test_the_record_stays_close_s`.
- **R8:** made a poll wait for the reading; `test_a_poll_never_waits_for_github`.
- **R9:** the one-reading-at-a-time guard; `test_twenty_polls_ask_once`. It covers `gh pr view` only, since the listing comes with slice 5.
- **R10:** made the board write a file; `test_the_board_s_reading_writes_nothing`.
- **R11:** moved a merged card; `test_both_places_say_what_github_says`, its merged row.
- **R12:** let forks into the listing; `test_the_open_ones_into_the_base_are_listed_in_one_call`.
- **R19:** the `land` check; `test_nothing_is_read_where_it_isn_t_on`, its two `land` rows.
- **R20:** `test_no_reader_of_the_state_is_left_out` was red until the new function had its row.
- **R21:** put `three writes` back; `test_agents_md_names_every_state_write`.

I put each break back and checked the file hashes against the originals.

`test_status_and_the_board_say_what_a_proposed_change_waits_on` changed as the Design says. It keeps its rows and now runs with GitHub unreadable.

`plan.md` was written after reading the code, and splits the work at 535. There is no `notes.md`.

## Evidence

```
$ uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_pr_reading.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_base_ci.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_board.py tests/test_windows.py tests/test_work_folder.py tests/test_sdlc.py
$ uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
$ ! git grep -n -i "three writes made\|never ask GitHub\|only close learns\|read it alone,\|nothing asks GitHub\|the board makes no call" -- AGENTS.md README.md docs scripts skills plugins
```

D1 says to wait for 535-checkout-from-remote, and 535 still hasn't landed, so I built no new code this round. R13–R18 and the `checks.md` section for R22 are still unbuilt, so this change isn't ready for review.

- FINDING: 536 was resumed before 535 landed. `main` has gained only 531 and a register entry since this branch began, and has none of 535's `remote_changes()`, `_ended_on_base()` or `cmd_checkout()`. 535's work is still uncommitted in its own worktree. Resuming me again before it closes will end the same way.

**What has to happen before I can continue**
1. 535 closes.
2. This branch is brought onto the base that includes it. 532 and 533 also edit nearby code, so expect some conflicts, mainly in `scripts/sdlc.py`, `AGENTS.md`, `docs/REFERENCE.md` and `skills/status/SKILL.md`.
3. I'm resumed for slices 5 and 6: `status`'s remote lines, the board's `On the remote` section, and `checks.md`.

**What changed this round**
- `intent.md` now has `depends_on: [535]`, as the option you chose says.
- `plan.md` says slices 5 and 6 wait on D1, and when they start.

R1–R12 and R19–R21 are as I left them last round. I reran `tests/test_pr_reading.py` and `tests/test_proposal_lifecycle.py`: 104 passed. I added no tests, so there are no new broken runs to report. `vet` reports one problem, in 537 (its spec is still the template), and none in this change.

I've left out the `- BUILT:` line for D1, because the part it's about doesn't exist yet. It belongs in the round that builds R13–R18 on 535's code.

## Evidence

```
$ uv run --quiet --group dev pytest -q -n 4 tests/test_pr_reading.py tests/test_proposal_lifecycle.py
$ ! git grep -n "def remote_changes\|def _ended_on_base\|def cmd_checkout" main -- scripts
$ git log --oneline dc99970b..main
$ git status --short && git -C <path-to-clone>/.claude/worktrees/535-checkout-from-remote status --short
$ uv run --quiet --script scripts/sdlc.py vet
```

R13–R18 and R22's `checks.md` section are built on 535's code, so every requirement in the spec now has code and a test or check. The work is uncommitted.

- BUILT: D1: `status`'s `■ On the remote` lines and the board's `On the remote` section, on 535's `remote_changes()`, `_ended_on_base()` and `sdlc.py checkout`, with no second copy of them.

## Slices built
- **Slice 5, `status` (R13, R14, R16, R18):**
  - `pr_reading.py` now also keeps the list of open pull requests, the newest 100. It shares the five-minute interval and ten-second limit with the other reads, and is asked last among those equally old.
  - `remote_proposals()` in `sdlc.py` picks out teammates' changes and words them, for both `status` and the board.
- **Slice 6, the board (R13, R15–R18):**
  - `/state.json` gains `remote_changes`, and `remote_note` for the reason some may be missing.
  - The page draws a card for each in its own section under the flow. I haven't looked at it in a real browser; its tests run on the suite's stand-in page.
- **R22:** `checks.md` has *The docs say GitHub is read*. It passes here and fails on the base branch's docs.

## Tests and broken runs
535's `tests/test_checkout.py` passes unedited. The wide run gave 2,934 passed and 88 skipped. Each break below was put back, and file hashes confirmed it.

- **R13:** I removed the closed-or-dropped rule, the folder rule and the change's-name rule in turn. The matching rows of `test_which_pull_requests_are_a_teammate_s` went red each time.
- **R14:** I listed a fetched branch twice, and `test_status_shows_each_on_the_remote` went red.
- **R15:** I emptied `remote_changes`, and `test_the_board_gives_each_teammate_s_change` went red. I left out the title, and `test_the_remote_section_shows_each_teammate_s_pull_request` went red.
- **R16:** four breaks:
  - Asking `needs_of()` about a teammate's change turned `test_one_is_nobody_s_open_work_here` red.
  - Adding one to the board's changes turned `test_the_board_counts_none_as_a_change_here` red.
  - Adding one to the page's open count turned `test_a_teammate_s_change_is_in_no_count` red.
- **R17:** I linked any address, and `test_a_teammate_s_title_and_link_are_never_markup` went red. I redrew on every poll, and `test_the_remote_section_keeps_focus_between_polls` went red.
- **R18:** I dropped the reason in each place. `test_a_listing_that_can_t_be_read_or_was_cut_says_so` and `test_the_board_says_why_some_may_be_missing` went red.
- **R4, R5, R6, R9 (the list's part):** I made the list always due and first. `test_status_asks_once_an_interval`, both R18 tests, `test_every_read_of_a_run_shares_one_limit` and `test_twenty_polls_ask_once` went red.
- **R22:** proved by its `checks.md` check, so it needs no broken run.

## Behaviour to know about
- `status` makes one list call every five minutes even when nothing is proposed here, because a teammate's change may be open.
- Until the first list is in, the board briefly shows the section saying the pull requests aren't read yet.

`plan.md` now says 535 has landed and describes slices 5 and 6 as built. There is no `notes.md`, and I raise no new decisions.

## Evidence

```
$ uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_pr_reading.py tests/test_checkout.py tests/test_board.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_base_ci.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_defaults.py tests/test_nothing_local.py tests/test_windows.py tests/test_work_folder.py tests/test_sdlc.py
$ uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 536
$ ! git grep -n -e "never ask GitHub" -e "read it alone, never the tracker" -e "only close learns" -- docs AGENTS.md README.md skills
$ git diff --quiet HEAD -- tests/test_checkout.py && git status --short && git log --oneline -1
```

The four tests the gate failed on now pass. All the fixes are in tests; no script changed. My earlier wide run didn't include these three test files. I haven't rerun the whole suite.

## What the gate showed, and the fix
- **`test_every_module_cache_is_reset_or_named`:** the board's two new in-memory names, `_PULLS` and `_PULLS_READING`, weren't listed. They are now in `RESET` in `tests/in_process.py`, because a new process starts with both empty.
- **`test_no_function_that_decides_by_a_stage_is_left_out`:** `board.state` now asks which changes are shipped, to know whose pull requests to read. It is now in the `shipped` group in `tests/test_stage_lifecycle.py`.
- **`test_status_shows_the_release_in_flight` (two cases):** this test, from 534, allowed no pull request call at all during `status`. R14 needs one, the list of open pull requests, so the test now allows only that one.

I loosened that last test, so I checked it still does its job. I made `status` look up the release's own pull request, and both cases went red on that call. I then put the code back and confirmed the file's hash.

The spec's Design doesn't name these three test files among the tests that change, so the reviewers will see edits it didn't predict. `plan.md` now lists them with the reasons.

There are no new decisions, and nothing is left in `notes.md`. The work is still uncommitted.

## Evidence

```
$ shasum -c /tmp/p536.sums && uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_land.py tests/test_stage_lifecycle.py tests/test_release_pull_request.py tests/test_pr_reading.py tests/test_checkout.py tests/test_proposal_lifecycle.py tests/test_modules.py
$ uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_train.py
$ uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
```
