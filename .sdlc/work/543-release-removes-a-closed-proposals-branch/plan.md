---
id: 543
slug: release-removes-a-closed-proposals-branch
kind: plan
created: 2026-12-23
updated: 2026-12-23
---

# 543 — Release removes the sdlc-release branch a closed pull request left behind · plan

> Written after reading the code, before any of it changed. `spec.md` holds the requirements.

## Files to change

- `scripts/closing.py`
  - `_ReleasePr`: a `leftover` attribute.
  - `_release_pr()`: sets `r.leftover` just before it hands a closed release back to be made
    locally, and marks its own plan `proposed`, for the nit.
  - `_release_leftover()` (new): reads the branch through `_release_foreign()` (so `--check` never
    fetches) and gives the spec's dict, or None with no branch there. Reuses `_others_commits()`,
    `_push_plan()` and `_commands_key()`.
  - `_leave_proposal()` (new): deletes through `_drop_release_branch()` on the yes that named it,
    else words `branch_left`, then forgets the release. It takes the local release's report, which
    isn't the one `r` holds.
  - `_others_commits()`: `ours`, further commits that aren't somebody else's, which the leftover's
    listing needs since the remote's base isn't read on that path.
  - `_forget_release()`: `keep`, the commit its ref stays on when the branch was left.
  - `_release_foreign()`: with no record, the commit that ref names is release's own.
  - `_release_question()`: names a leftover commit the proposal replaces.
  - The module's docstring.
- `scripts/sdlc.py`: `cmd_release()` reports `leftover` and calls `_leave_proposal()` where it
  called `_forget_release()`; `_Release` (`proposed`, `here`), `_after_bump()` and
  `_restore_release()` for the nit; the `--approved` help; the `RELEASE_RECORD` comment.
- `skills/release/SKILL.md`: Steps 1 to 4. `allowed-tools` as they are.
- `docs/REFERENCE.md` (*Through a pull request*), `AGENTS.md` (*Only the named steps push*; nothing
  under *Architecture*).
- Tests: `tests/test_release_pull_request.py`, `tests/test_skills.py`, `tests/test_modules.py`
  (`CLOSING_NAMES`: `_leave_proposal` in place of `_forget_release`, which `sdlc.py` no longer
  calls).
- `checks.md` (new), one section: *The docs name the deletion*.

No state, move or guard is added to `RELEASE_LIFECYCLE`, and neither new function reads `r.stands`
or `r.fresh`, so `tests/test_release_lifecycle.py` needs no row.

## Work order

1. **The deletion** (R1 to R8). `leftover` in `--check`, the run with its key, each reason to leave
   the branch, `branch_left` with its command. The leased push and its callers (R13).
2. **The next proposal** (R9 to R11). The kept ref, accepted by `_release_foreign()`, and the
   question's words.
3. **The nit** (R15, R16). `_restore_release()` removes what `after_bump` created, for a release
   through a pull request alone.
4. **The skill and the docs** (R12, R14).

One departure from the spec's design, inside R16: a new `.gitignore` the command writes can
un-ignore a file of the person's, which `_untracked()` then lists and no earlier list held. So the
first `after_bump` also notes every file here that git doesn't track, ignored or not (`here`), and
only a file outside that is removed.

## Tests

In `tests/test_release_pull_request.py`, each against its bare remote, unless named.

| Requirement | Test |
|---|---|
| R1 | `test_a_closed_one_s_branch_is_deleted_on_the_yes_that_named_it` |
| R2 | `test_a_commit_somebody_pushed_is_never_deleted`, before `--check`, after it and just before the deletion; `test_only_their_commits_are_listed` |
| R3 | `test_no_branch_is_deleted_without_its_yes`, no key and another key; `test_a_closed_one_with_the_key_at_local_is_released_here` |
| R4 | `test_git_push_off_deletes_nothing` |
| R5 | `_removed_by_its_command()`, run at the end of each case above and of `test_a_remote_that_refuses_deletions_keeps_the_branch` |
| R6 | `test_a_leftover_never_stops_a_local_release`, gone and unreadable; `test_a_push_the_record_missed_is_still_release_s_own` |
| R7 | `test_check_of_a_closed_one_writes_nothing`; `test_a_local_release_is_as_it_was` |
| R8 | `test_a_proposal_with_no_pull_request_keeps_its_branch` |
| R9, R10 | `test_the_next_proposal_goes_on_after_a_closed_one`, deleted and left; `test_the_ref_keeps_the_commit_that_is_on_the_branch`; `test_check_writes_nothing_and_words_each_question` |
| R11 | `test_a_commit_on_top_of_a_leftover_still_stops_the_next_proposal`; `test_a_commit_somebody_pushed_is_never_deleted`, whose next proposal is refused |
| R12 | `tests/test_skills.py::test_release_deletes_a_leftover_only_on_the_yes_that_named_it` |
| R13 | `tests/test_skills.py::test_only_the_named_steps_push` |
| R14 | `checks.md`, *The docs name the deletion*; `test_agents_md_architecture_stays_a_map` |
| R15 | `test_a_failed_proposal_removes_what_after_bump_created`, four cases |
| R16 | `test_a_failed_proposal_keeps_what_may_be_the_person_s`; `tests/test_release.py::test_a_failed_after_bump_leaves_a_new_file_it_staged_untracked` |

## Rollback

`git revert` undoes the code, the skill and the docs. It doesn't bring back a branch already
deleted from a remote: `git push <remote> <sha>:refs/heads/sdlc-release` does, with the sha the
question's `leftover` showed, while a clone still holds that commit. A ref kept in a clone,
`refs/sdlc/proposed/sdlc-release`, is one the reverted code ignores and the next proposal overwrites;
`git update-ref -d refs/sdlc/proposed/sdlc-release` removes it.
