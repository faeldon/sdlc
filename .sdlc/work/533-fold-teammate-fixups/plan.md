---
id: 533
slug: fold-teammate-fixups
kind: plan
created: 2026-12-22
updated: 2026-12-22
---

# 533 — Close takes a teammate's fixups on a change's pull request into its commit · plan

> Written from spec.md after reading the code; the reviews read the change against it.

## Files to change

- `scripts/closing.py`
  - `_Close`: `fold` (the tip, the starting point, the commits and what they delete) and `foreign`
    (the refusal for commits that can't be folded).
  - `_read_fixups()` (new): reads the change's branch on the remote once a run, in place of the read
    `_foreign_commits()` did. It fetches as today in a run, and in `--check` into a temporary object
    directory. `_sort_fixups()` (new) says which commits are fixups and which are refused.
  - `_foreign_commits()`: words what was read, and reads nothing itself.
  - `_commands_key()`, `_agreed()`, `_covered()`: a pending fold is part of what a yes names.
  - `_credited()`, `_an_agent()` (new, pure): the `Co-authored-by:` lines.
  - `_folded()` (new), called by `_make_proposal()` after `_rebased()`; `_rebased()` names the files
    that conflict.
  - `_close_pr()`, `_propose()`, `_question()`, `_check_pr()`, `_base_moves()`: the state, the
    record, the words and the preview.
  - `_ask_remote()` takes an `env`; `_git_said()`, `_holds()` and `_read_commit()` (new) read git
    under one. `_pushed_last()`, `_named()` and `_by_hand()` (new) are the words and commits the
    refusals and the question share. `_unfetched()` words a fetch that failed, and `_one_line()`
    quotes a path that doesn't print. `_overlaps()` says whether a path is in the work folder or
    replaces it.
  - Reused as they are: `_push_change()`, `_pr_commit()`, `_save()`, `_git_bytes()`,
    `_shipped_again()`, `_remote_tip()`, `_held_here()`.
- `scripts/sdlc.py`: the comment on `PROPOSALS`, `--approved`'s help.
- `scripts/run_records.py`: comments on `PROPOSAL_LIFECYCLE` and `proposal_state()`.
- `skills/close/pull-request.md`, `docs/REFERENCE.md`, `docs/PROCESS.md`, `AGENTS.md`.
- `tests/test_pull_request.py`: the fold tests; the second half of
  `test_a_commit_close_didn_t_push_is_never_overwritten` uses a diverged branch.
- `tests/test_proposal_lifecycle.py`: `fixup`, a third way to be `stale`.
- `tests/test_modules.py`: the git override tables.
- `.sdlc/work/533-fold-teammate-fixups/checks.md` `(new)`: R17.

## Work order

1. **The credit lines.** `_credited()` and `_an_agent()`, pure, with their portable tests.
2. **Reading and asking.** `_read_fixups()`, the refusals, the key, the question and the preview.
   At the end of it `--check` asks, and a run without the yes refuses and changes nothing.
3. **The fold.** `_folded()`, the record's `folded`, the push's lease, the report.
4. **Its edges.** A race with the push, a moved base, a change shipped again, a stop at each step,
   the finish after a merge.
5. **The lifecycle and override tables**, then the docs and `checks.md`.

## Tests

All in `tests/test_pull_request.py` unless named.

- R1, R7: `test_a_yes_folds_the_fixups`. R7, R8: `test_each_author_is_credited_once` and
  `test_no_credit_names_an_agent`, both portable, and `test_an_agent_s_fixup_is_folded_uncredited`;
  `test_an_author_s_name_forges_no_trailer`.
- R2: `test_check_names_every_fixup_and_writes_nothing`.
- R3: `test_nothing_is_folded_without_its_own_yes`.
- R4: `test_a_fixup_that_arrives_before_the_push_is_kept`.
- R5: `test_a_diverged_branch_is_refused`, and, for one put back after a stopped fold (R11 too),
  `test_fixups_taken_off_after_a_stopped_fold_have_a_way_on`; for one that can't be fetched,
  `test_a_branch_that_can_t_be_fetched_is_no_rewrite`.
- R6: `test_a_fixup_under_the_work_folder_is_refused`, other spellings of the folder included, and
  a symlink in place of its parent.
- R9: `test_a_moved_base_and_fixups_take_one_run`, `test_a_fold_that_conflicts_changes_nothing`.
- R10: `test_a_change_shipped_again_and_fixups_take_one_run`.
- R11: `test_a_fold_resumes_from_any_stop`.
- R12: `test_a_folded_change_is_found_once_it_lands`.
- R13: `test_the_preview_names_what_a_fixup_deletes`,
  `test_a_path_can_t_hide_another_in_the_preview`.
- The design's drop, which folds nothing: `test_a_drop_folds_no_fixup`.
- R14: `tests/test_proposal_lifecycle.py`, its state, move and reader tests on `fixup`.
- R15: the two push tests in `tests/test_skills.py`, unedited.
- R16: `test_a_local_close_stays_local`, `tests/test_adoption.py`, `tests/test_archive.py`, unedited.
- R17: `checks.md`.

## Rollback

`git revert` undoes the code. It doesn't undo a fold already made: the teammate's own commits are
then off the remote branch, though their content is in the change's commit and git keeps the
originals for its prune time (`git log <the fold's tip>`, which the question's `fold.tip` named).
A `folded` key left in `sdlc-proposals.json` by a stopped run is ignored by the older code, which
then refuses the branch as foreign; its refusal prints the command that puts the branch back.
