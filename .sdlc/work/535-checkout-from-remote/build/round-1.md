Change 535 is built and uncommitted, but one existing test, `tests/test_modules.py::test_the_line_between_script_and_module_holds[closing]`, is red. The spec forbids the edit that would fix it, so the first decision below is blocking. Expect the gate to be red on that test until it is answered.

## Slices built

1. **A worktree from a remote branch.** `sdlc.py checkout NNN` works for a hand-pushed branch and for a proposed one, which it starts one commit before its `Close`. It includes every refusal and the worktree's own counter.
2. **The proposal record.** `closing.py` gains `proposed_entry()` and `adopt_proposal()`. The record is written before the worktree and taken back if the worktree can't be made. Close and drop refuse when a pull request known by its link can't be read.
3. **`worktree_setup`.** It runs once from the base branch's config, with the lock released. A failure is a warning.
4. **Finding it.** `status` prints `■ On the remote`. The status skill, `docs/REFERENCE.md`, `docs/FEATURES.md` and `AGENTS.md` describe the command, and `checks.md` holds the two acceptance checks.

## Tests

- `tests/test_checkout.py` is new: 70 tests, all passing.
- Twelve related test files: 1384 passed, 1 skipped.
- `tests/test_modules.py` without the red test: 180 passed.
- `tests/test_proposal_lifecycle.py` gained three lines and lost none.
- My one full run came before the last fixes. It failed on the red test above and on three others: a long line in `AGENTS.md`, unused fixtures in my tests, and `checkout` reading the stage directly. Those three are fixed. I haven't repeated the full run.

## Broken run for each requirement

Both scripts matched their pre-proof copies byte for byte afterwards. While doing this I rewrote three tests that stopped on a key, index or unpack error, so they now fail on an assertion.

- **R1:** wrote to the main checkout's counter; `test_a_pushed_branch_gets_its_worktree` went red.
- **R2:** started the worktree from the remote branch's tip; `test_a_proposed_change_is_checked_out_before_its_close` went red.
- **R3:** the same break gave the branch an upstream; `test_a_pushed_branch_gets_its_worktree` went red.
- **R4:** ignored an existing local branch; `test_a_local_branch_at_the_commit_is_used_as_it_is` went red.
- **R5:** matched the change by prefix; two rows of `test_the_change_is_named_as_everywhere` went red.
- **R6:** never refused a moved local branch; `test_it_refuses_and_changes_nothing[branch_moved]` and `test_a_local_branch_at_the_close_commit_says_how_to_go_on` went red.
- **R7:** skipped the commit-count check; the `count` row of `test_a_close_that_isn_t_a_proposal_is_refused` went red.
- **R8:** put the wrong commit under the proposal ref; `test_the_record_is_the_first_machine_s` went red.
- **R9:** recorded the pull request's number; `test_the_first_close_here_asks_whatever_was_answered_there` went red.
- **R10:** left out the commit whose text the pull request shows; `test_a_close_that_waits_leaves_the_text_alone` went red.
- **R11:** checked only for a number, not a link; `test_a_close_that_can_t_read_it_changes_nothing` and `test_a_dropped_change_s_close_that_can_t_read_it_refuses` went red.
- **R12:** inverted the link condition; `test_status_says_a_pull_request_was_opened_elsewhere` went red.
- **R13:** made no record; the three tests for a close that waits, refreshes and finishes went red.
- **R14:** kept any record already here; `test_an_entry_already_here[False]` went red.
- **R15:** skipped the undo; `test_a_worktree_that_can_t_be_made_takes_the_record_back[False]` went red.
- **R16:** read the change's own config; `test_the_base_branch_s_setup_runs_once_after_the_worktree` went red.
- **R17:** treated any exit as success; `test_a_setup_that_goes_wrong_leaves_the_worktree[fails]` went red.
- **R18:** wrote to the main checkout's counter; both rows of `test_it_claims_no_number` went red.
- **R19:** ignored a counter lower than the change's number; `test_the_worktree_s_own_counter[001-003]` went red.
- **R20, R21:** detached the new worktree's HEAD; `test_every_reader_finds_it` and `test_a_hand_pushed_change_closes_here` went red.
- **R22:** added `checkout` to `READ_ONLY`; `test_no_rule_grants_it` went red.
- **R23:** stopped leaving out ended changes; `test_status_lists_a_change_only_the_remote_has` went red.
- **R24, R25:** proved by `checks.md`, so they need no broken run. Both checks pass.

## Choices the spec doesn't spell out

- If a failing `post-checkout` hook leaves the worktree standing, `checkout` keeps it and its record, and warns.
- If the base branch's config won't parse, setup is skipped with a warning.
- If two remote branches match the number, it refuses and lists both.
- `■ On the remote` lists any remote branch shaped like `NNN-slug`, so a teammate's work in progress shows too.

`plan.md` replaces the scaffold and records the R25 conflict. There is no `notes.md`, as nothing was left over.

## Decisions

- DECISION: [blocking: spec] May this change add three names to `tests/test_modules.py`? The Design has `sdlc.py` call `_ask_remote`, `adopt_proposal` and `proposed_entry` in `closing.py`. That test fails on any such call missing from its `CLOSING_NAMES` list, and R25 forbids editing the file. Recommend changing R25: the intent protects only the new, close, adoption and numbering tests, and this is the list's normal upkeep.
  - OPTION: change R25 to: The existing new, close, adoption and numbering tests pass unedited. A checks.md section, *No existing test was edited*, fails if the diff touches an existing test file other than tests/test_proposal_lifecycle.py and tests/test_modules.py, and there only by added lines — the guard stays honest and the suite goes green; one more existing test file gains lines
  - OPTION: keep R25 — no other test file changes; the code must then reach `closing.py` in a way the guard can't see, which defeats the guard
  - WHY: the spec's Design and R25 can't both hold while that guard stands
- DECISION: [default: spec] Should `drop` also refuse when a pull request opened on another machine can't be read? R11 names close only. Going ahead with refusing unless told otherwise.
  - OPTION: refuse — a change already merged can't be dropped by mistake; dropping it needs GitHub reachable
  - OPTION: let the drop go on — works offline; it could mark a merged change as dropped
  - WHY: `drop` already refuses this way for a pull request opened on this machine

## Evidence

```
$ uv run --group dev pytest -q tests/test_checkout.py
$ uv run --group dev pytest -q tests/test_proposal_lifecycle.py tests/test_pull_request.py tests/test_registry.py tests/test_skills.py tests/test_feature_map.py tests/test_suite_shape.py tests/test_stage_lifecycle.py tests/test_windows.py tests/test_work_folder.py tests/test_nothing_local.py tests/test_adoption.py tests/test_defaults.py
$ uv run --group dev pytest -q tests/test_modules.py --deselect "tests/test_modules.py::test_the_line_between_script_and_module_holds[closing]"
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 535
$ git grep -n -e "worktree_setup" -e "sdlc-proposals.json" -e "■ Train" -- AGENTS.md README.md docs scripts/closing.py
```

Change 535 is now complete, and the full gate is green: 8232 passed, 109 skipped, with lint, formatting and plugin validation passing. The work is uncommitted.

- BUILT: D1: listed `_ask_remote`, `proposed_entry` and `adopt_proposal` in `CLOSING_NAMES` in `tests/test_modules.py` (four added lines, none removed). The `checks.md` section *No existing test was edited* now allows added lines in that file and in `tests/test_proposal_lifecycle.py`, and nothing else.

## What changed this time

- **The red test:** `test_the_line_between_script_and_module_holds[closing]` failed before on exactly those three names and now passes.
- **R25's check:** both acceptance checks pass. `checks.md` proves R25, so it needs no broken run. I still ran the check's script against older base commits: it failed on other edited test files, and separately on removed lines.
- **`plan.md`:** the conflict paragraph now says how D1 settled it, and `tests/test_modules.py` is in the list of files to change.
- **Everything else:** no code in `scripts/`, the skills or the docs changed since my last report, so its broken-run proofs for R1–R23 still stand. No count or list in the docs was affected.

D2 is still open, and the build follows its default: `drop` refuses when a pull request opened on another machine can't be read. There is no `notes.md`, and I have no new decisions to raise.

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 535
$ uv run --quiet --script scripts/sdlc.py accept 535
```
