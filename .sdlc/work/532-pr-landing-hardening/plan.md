---
id: 532
slug: pr-landing-hardening
kind: plan
created: 2026-12-22
updated: 2026-12-22
---

# 532 — PR landing closes the gaps its first phase left open · plan

> Written after reading the code, before building. Read by the review and by `/sdlc:ship`; updated
> whenever the build departs from it.

## Files to change

- `scripts/trackers/github.py`: a module-level pattern and the pure static method
  `Tracker.defused(text)`, beside `closing()`; `delete_branch` in `ALLOWS`; `proposal()`'s
  docstring.
- `scripts/closing.py`:
  - `_pr_text()` calls `defused()` on the intent and the review, when the tracker has it, before the
    closing lines go on top and before `_fitted()`.
  - `_landed_drop(c)` (new) words the refusal for a dropped change that merged; `_close_dropped()`
    calls it at its two returns.
  - `_Close.verified` (new), set by `_step_unrecorded()` and used by `_step_delete_branch()`.
  - `cmd_pr_check()`: one more line of advice.
- `skills/setup/SKILL.md`: Step 0's `complete` stop and Step 6, within its 150 lines.
- `docs/REFERENCE.md`, *Landing through a pull request*; `docs/CONTRIBUTING.md`, *Writing a
  tracker*.
- `tests/conftest.py`: the fake `gh`'s settings answer gains `deleteBranchOnMerge`.
- `tests/test_pull_request.py`: a reader of closing pairs of its own, `_merge()` closing what it
  reads, and the tests below.
- `tests/test_adoption.py`: the two handoff tests.
- `tests/test_skills.py`: Step 3's flag, and setup's rules.
- `tests/test_stage_lifecycle.py`: `_landed_drop()` listed among the functions that ask only
  whether a change is dropped.
- `.sdlc/work/532-pr-landing-hardening/checks.md` (new): R15 and R18.

Reused, not derived again: `_unmerged()`'s form of the recovery command, `sdlc.frontmatter_list()`
and `sdlc._git()`; in the tests `_plugin_copy()`, `_by()`, `_probe()`, `_proposed()`, `_more()`,
`_merge()`, `_dropped()`, `_push_theirs()`.

## Work order

1. **The body.** `defused()` with its portable test, then `_pr_text()` through close and the fake
   merge, whose reading of a body is widened first so R2 is seen to fail. R1 to R4.
2. **The drop that merged.** `_landed_drop()`. R5 to R7.
3. **Finishing after a stopped refresh.** The tip read at `verify`. R8, R9.
4. **The handoffs.** Two tests with real child processes; a fault they find is fixed here. R10, R11.
5. **`pr-check`.** The setting, its line and the call count. R13, R14.
6. **The skills and docs.** Step 3's pin, setup's two mentions, the two docs, `checks.md`. R12, R15,
   R16, R18.
7. **What stays.** The local close, archive, push and adoption tests, unchanged. R17.

## Tests

- R1, R4: `test_no_closing_pair_survives_defusing`, `test_prose_with_no_pair_is_sent_as_it_is`
  (`portable`).
- R2, R3: `test_the_prose_closes_nothing`, `test_what_the_change_closes_still_closes`.
- R5, R6, R7: `test_a_dropped_change_that_merged_keeps_what_was_shipped_since`,
  `test_a_dropped_change_that_merged_is_put_back_and_finished`,
  `test_commits_after_the_drop_are_named_before_the_reset`; and, for a drop never committed,
  `test_a_drop_never_committed_is_undone_in_the_file`.
- R8, R9: `test_unrecorded_finishes_after_a_refresh_that_stopped`,
  `test_a_commit_after_unrecorded_verified_is_never_lost`.
- R10, R11: `test_the_plugins_own_pull_request_is_proposed_through_both_handoffs`,
  `test_the_plugins_own_merged_pull_request_finishes_through_both_handoffs`.
  R11 compares the arguments each script was handed, by a probe in the scratch copy, as well as how
  the close ended. The spec says a flag dropped at either handoff makes the child refuse, and one
  doesn't: the first script records the yes before the second handoff, so the second script finds
  it there with `--approved` lost.
- R12: `test_a_pull_request_s_question_is_the_script_s`, extended.
- R13, R14: `test_pr_check_on_a_repo_that_is_ready`, `test_pr_check_s_advice_never_fails_it` and
  `test_pr_check_says_what_it_couldn_t_read`, extended.
- R15, R18: `checks.md`.
- R16: the existing setup tests, and `test_setup_never_allows_pr_check`.
- R17: the existing tests, unchanged.

## Rollback

`git revert` covers the code. It doesn't touch the text of a pull request already opened: its quoted
references stay as they are, which costs nothing. Nothing else is written outside the repo, and the
proposal record's shape doesn't change, so an older copy reads a newer one's record.
