---
id: 551
slug: unrecorded-commit-mid-check-test
tier: 1
impact: none
stage: shipped
created: 2026-12-24
opened: 2026-12-24T09:01Z
updated: 2026-12-24
shipped: 2026-12-24
idea:
depends_on:
serves: [O2]
origin: self
---

# 551 — A commit made while `--unrecorded`'s checks run is pinned by a test

## Problem

`/sdlc:close --unrecorded`, for a pull request GitHub merged in a shape close won't count, reads the
branch's tip into `c.verified` before it runs its checks (`scripts/closing.py`,
`_step_unrecorded()`, line 3337). A later step moves the branch only if it still holds that commit
(`update-ref … c.verified`, line 1831). That order is what keeps a commit made during the checks:
one that lands while `_unmerged()` runs makes the move fail, and the branch keeps it.

Nothing pins that order. 532's R9 test, `test_a_commit_after_unrecorded_verified_is_never_lost`
(`tests/test_pull_request.py:1586`), adds its commit only after `_step_unrecorded` has returned. So
the test would still pass if the `c.verified` read moved below `_unmerged()`, and a commit made
during the checks would then be read as verified and lost. 532's test review raised it as nit
2026-12-23-4.

## Outcome

- A test makes a commit on the change's branch from inside `_unmerged()` during an `--unrecorded`
  close, and asserts the close refuses at the branch's move and the branch still holds that commit.
- Moving the `c.verified` read in `_step_unrecorded()` below its `_unmerged()` call fails that test.
  The builder shows it red with the read moved, then puts the read back.
- **Moves O2:** close's guard against losing a commit made mid-close is pinned for each place the
  commit can land, so a refactor of `_step_unrecorded()` can't drop it unseen.

## Adds or removes

Adds one test, or a third case of the existing parametrized one. No code changes.

## Affected

- **Area:** close's pull-request finish, in its tests only.
- **Files & components:** `tests/test_pull_request.py`.
- **Downstream:** the gate alone.
- **Contracts:** none: `scripts/closing.py` doesn't change.

## Constraints

- No change to `scripts/closing.py`.
- The test stays unmarked, as the file's tests are: it leans on the fake `gh` Windows can't run.

## Open questions

None.

## Approach

Extend `test_a_commit_after_unrecorded_verified_is_never_lost` with a case that patches
`sdlc.closing._unmerged` to make the commit (`_more(tree)`) before calling the real one, or add a
sibling test that does. Assert as the other cases do: exit 1, the refusal names the failed branch
step, and `git rev-parse <branch>` is the commit made. Check that it fails with the read moved, then
revert.

Nits taken in: 2026-12-23-4.
