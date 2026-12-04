---
id: 243
slug: stage-only-own-edits
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 243 — Ship and close stage only what their own step changed · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/sdlc.py`: `cmd_resolve()`. A new `_unstaged(tree)` beside `_unmerged()` (same `-z`, no
  strip; worktree against index); a new `_blocking(tree)` (`git status --porcelain -z`, paths
  only). `continue` reads `outside` before any `git add`, stages it with `git add -A -- <path>`,
  adds it to the pending blob through the existing `_set_pending()`, and reports it; both
  refusals (`the rebase won't go on`, `the rebase stopped`) name `_blocking()`'s paths. `finish()`
  is reused unchanged: it already lists everything pending in `resolved` and `conflicts.md` and
  drops `.sdlc/last-id`. The report gains `outside: []`. Docstring updated.
- `scripts/closing.py`: `_close_commit()` takes the register from `git show HEAD:<reg>`, plans on
  it with the existing `_branch_register_plan()`, stages the plan as a blob (`hash-object -w
  --stdin --path`, bytes in; `update-index --add --cacheinfo`), and writes the working copy only
  when it equals `HEAD`'s, or when the plan on the working copy has no refusals and a re-read
  still matches; else leaves it and says why. A new optional `left: dict` argument carries
  `register_left` back; `_step_remove_folder()` passes `c.report`. The failure path restores the
  working copy only when close wrote it. Docstring updated. As built: the blob is staged whenever
  `HEAD` tracks a register, even when close's plan leaves it unchanged, so the index holds close's
  text and nothing another session may have staged in the gap; a failed `hash-object` undoes and
  stops like any other step.
- `skills/ship/conflict.md`: one paragraph after the `--continue` block on `outside`, Step 3 named,
  the abort rule kept.
- `docs/REFERENCE.md`: the register paragraph says close edits the committed register and leaves
  another session's uncommitted edit for its `inbox-commit`.
- `tests/test_sdlc.py`: R1–R4's three tests.
- `tests/test_skills.py`: R5's test.
- `tests/test_register_lands.py`: R6–R9's three tests. `test_close_and_inbox_commit_keep_both_entries`
  (134 R7) asserts the old behaviour this change reverses (the late entry in the `Close` commit,
  `inbox-commit` then finding nothing): it is rewritten to the new outcome (the late entry left
  uncommitted, then filed by its own `inbox-commit`), which is the intent's `reworks: [134]`.

## Work order

1. **resolve stages and names edits outside the conflict (R1–R3).** Tests first
   (`test_resolve_continue_stages_edits_outside_the_conflicted_files`,
   `test_resolve_outside_never_names_a_cleanly_merged_file`), then `_unstaged()` and the
   `continue` branch.
2. **resolve's refusals name what blocks (R4).** `test_resolve_refusal_names_what_blocks_the_rebase`,
   then `_blocking()` in both refusals.
3. **conflict.md (R5).** `test_ship_conflict_says_edits_outside_the_list_are_named`, then the
   paragraph.
4. **close commits from HEAD's register (R6, R7, R10).** `test_close_commits_only_its_own_register_edits`
   (portable) and the rewrite of the 134 R7 test, then `_close_commit()`'s blob staging and
   working-copy merge.
5. **close leaves a register it can't merge into (R8).**
   `test_close_leaves_a_register_it_cannot_merge_into_and_says_why`, then `register_left`.
6. **a failed Close commit keeps the other edit (R9).**
   `test_a_failed_close_commit_keeps_another_sessions_register_edit`, then the failure path.
7. Docs: `_close_commit()`'s and `cmd_resolve()`'s docstrings, REFERENCE.md.

## Tests

- R1, R2: `test_resolve_continue_stages_edits_outside_the_conflicted_files` (`tests/test_sdlc.py`).
- R3: `test_resolve_outside_never_names_a_cleanly_merged_file` (`tests/test_sdlc.py`).
- R4: `test_resolve_refusal_names_what_blocks_the_rebase` (`tests/test_sdlc.py`).
- R5: `test_ship_conflict_says_edits_outside_the_list_are_named` (`tests/test_skills.py`).
- R6, R7: `test_close_commits_only_its_own_register_edits` (`tests/test_register_lands.py`,
  `portable`), and the rewritten `test_close_and_inbox_commit_keep_both_entries`.
- R8: `test_close_leaves_a_register_it_cannot_merge_into_and_says_why`.
- R9: `test_a_failed_close_commit_keeps_another_sessions_register_edit`.
- R10: `test_close_files_and_retires_in_the_close_commit` (`tests/test_register_lands.py`) and
  `test_a_rerun_never_calls_a_written_close_commit_new` (`tests/test_push.py`), unchanged.

## Rollback

`git revert` of the change's commit undoes all of it: no data is written outside the repo, no
format changes (the new report keys `outside` and `register_left` are read by nothing but a
person). A close run under this change that left another session's entry uncommitted leaves it
exactly where that session's `inbox-commit` expects it, so no cleanup follows a revert.
