---
id: 407
slug: train-reading-asks-git-less
kind: plan
created: 2026-12-16
updated: 2026-12-16
---

# 407 — The train's plain reading asks git less · plan

> Written after reading `landing.py`'s reading (`_train_command()` → `_train_reading()`), the git
> memo in `factory.py` and the bound tests in `tests/test_train.py`, and after the before profile
> (`notes.md`, `## Reading profile (before)`), which chose the cuts.

## Files to change

- `plugins/factory/scripts/landing.py`: `_landing_commit()` reads the tip's message and its
  intent in one `git show` (cut A, kind 3); `_change_checkouts()` takes each checkout's branch
  from the `worktree list` the reading already asked, `current_branch()` only for a checkout with
  none (detached, mid-rebase) (cut B, kind 3, as `sdlc.py`'s `_change_trees()` does since 385 R8).
- `plugins/factory/scripts/factory.py`: `_rebasing()` asks both `--git-path`s in one `rev-parse`
  (cut C, kind 3). Docstrings of the three functions say so.
- `tests/test_train.py`: `READING_GIT_BOUND`, `TRAIN_GIT_BOUND` and `STEP_GIT_BOUND` lowered to
  the measured figures with their margins, comments updated; new
  `test_a_carried_fix_already_made_is_done_with` (R8).
- `.sdlc/work/407-train-reading-asks-git-less/notes.md` (new): profiles before and after, the
  cuts, the test durations.
- `.sdlc/work/407-train-reading-asks-git-less/checks.md` (new): Reading profile, Cuts named, Train
  tests unchanged, Nothing kept, Test durations.
- Reused, not re-derived: `factory.worktrees()` and `factory._all_checkouts()` (the same memoised
  `worktree list --porcelain`), `factory._git_call()` for the combined `show`, `factory.current_branch()`.
- Not taken: a cut kind 1 (`build_due()` is never reached on this train: no `[commands] build`)
  and kind 2 (no commit-keyed read repeats after a boundary in the profile).

## Work order

1. Profile on the base branch's code (throwaway `tests/prof407_scratch.py`, never committed) and
   the before durations: `notes.md`'s before sections.
2. Red: `READING_GIT_BOUND` set to R3's ceiling, 316; the bound test fails at 329.
3. Cut A, then C, then B, each followed by the bound test and `test_the_memo_changes_no_reading`
   by name; the bound test goes green once the count is under 316.
4. After profile, then the three bounds set to their measured figures plus margin.
5. R8's test, shown red by removing the already-made `unlink` for a run, then green.
6. `checks.md`, the after durations, notes, and the full suite through `factory.py check`.

## Tests

- R1, R2, R7: `checks.md` sections over `notes.md`.
- R3: `test_a_driven_train_reads_git_within_its_bound` with the lowered `READING_GIT_BOUND`.
- R4: `test_a_driven_train_of_two_starts_few_git_processes`,
  `test_a_driven_trains_steps_read_git_within_their_bound` with lowered bounds.
- R5: `test_the_memo_changes_no_reading` and the rest of `test_train.py`, `test_git_reads.py`,
  `test_autopilot.py`; `checks.md`'s Train tests unchanged.
- R6: `test_git_reads.py`; `checks.md`'s Nothing kept.
- R8: `test_a_carried_fix_already_made_is_done_with`.
- R9: the gate.

## Rollback

`git revert` undoes all of it: no state field, no file outside the change folder, nothing
published. The profile harness is never committed.
