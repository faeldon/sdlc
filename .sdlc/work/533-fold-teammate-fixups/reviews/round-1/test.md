VERDICT: CHANGES

- CHANGE: .sdlc/work/533-fold-teammate-fixups/checks.md:21: `grep -qi "fold"` can't fail, because it matches "folder": at HEAD it already hits 64 lines of `docs/REFERENCE.md` and one of `skills/close/pull-request.md`, and `grep -iw fold` hits none. So R17's "both name the fold" is unproven. Match whole words instead, e.g. `flat "$doc" | grep -qiwE "fold|folds|folded"`.

## Notes

**Coverage.** R1–R16 each have a test that I expect would fail without the change, or, for R15 and R16, existing tests left unedited. The builder reports a red run for each of R1–R14 after breaking the code. I did not repeat those runs.

- R1, R7: `test_a_yes_folds_the_fixups`, `test_each_author_is_credited_once`
- R2: `test_check_names_every_fixup_and_writes_nothing`
- R3: `test_nothing_is_folded_without_its_own_yes`
- R4: `test_a_fixup_that_arrives_before_the_push_is_kept`
- R5: `test_a_diverged_branch_is_refused`
- R6: `test_a_fixup_under_the_work_folder_is_refused`
- R8: `test_no_credit_names_an_agent`, `test_an_agent_s_fixup_is_folded_uncredited`
- R9: `test_a_moved_base_and_fixups_take_one_run`, `test_a_fold_that_conflicts_changes_nothing`
- R10: `test_a_change_shipped_again_and_fixups_take_one_run`
- R11: `test_a_fold_resumes_from_any_stop`
- R12: `test_a_folded_change_is_found_once_it_lands`
- R13: `test_the_preview_names_what_a_fixup_deletes`
- R14: the `fixup` case in `tests/test_proposal_lifecycle.py`
- R17: `checks.md` only, with the gap above

The one existing test that was rewritten (a plain fixup is now a rewritten branch) is the change the spec names under *Contracts touched*, and it keeps the "never overwrites" assertion.

**The check in `checks.md`** ("The docs say a teammate's commits are folded in"): I did not run it. I expect it to pass on this tree and to leave it unchanged. Without the change it would fail on the "aren't taken up" and `Co-authored-by` lines, but not on the `fold` line.

**The run.** `build/round-1.gate.md` records `GATE: PASS` for `./check.sh --round`, `Scope: round`, exit 0. The excerpt I searched showed no test count, so I can't quote one. I ran `uv run --group dev pytest -q` on `test_a_yes_folds_the_fixups` and `test_check_names_every_fixup_and_writes_nothing` in `tests/test_pull_request.py`: 2 passed.

**Nits**
- NIT: tests/test_pull_request.py:1749: no test drops a waiting change that has a teammate's fixup on its branch; the design says the drop withdraws the pull request and folds nothing {tests S med}
- NIT: tests/test_pull_request.py:192: the `CREDIT` messages are all invented; add one copied from a real ship commit in history, with its full body and `Sdlc-*` trailer block, since `_credited()` reads text an agent wrote {tests S low}
