---
id: 422
slug: landing-robustness-undo-first-ignored-digest-checks-proof
tier: 1
impact: patch
stage: shipped
created: 2026-12-17
opened: 2026-12-17T09:44Z
updated: 2026-12-17
shipped: 2026-12-17
idea:
depends_on:
serves: [O3]
origin: self
---

# 422 — The train records its undo before it moves a branch, ignored files never move a build's digest, and the arbiter counts a checks.md proof

## Problem

Three robustness gaps left in the landing and review code, each filed as a nit by the change that
found it:

- **`train --begin` moves branches before it records how to undo them (nit 2026-12-17-13).**
  415 taught `train --begin` to bring a far-behind change up to date (`_bring_up_behind()` in
  `plugins/factory/scripts/landing.py`, around line 3310) before the first stack. The move happens
  before the train state is written, and the undo `fresh_branch()` returns is discarded, so a crash
  between the two leaves moved branches with no record of them; and the train's `pre` commit,
  taken after the move, puts an ejected or stopped change back on the moved commit rather than
  where it was (the security reviewer's Medium on 415).
- **A base-ignored file can still move a build's identity (nit 2026-12-17-12).** 415 made the
  review-staleness check leave out what the base branch ignores (`_unlanded()`), but
  `factory._tree_hashes()` still counts such a path in its two other readers: the gate's
  before/after compare (whether the gate changed the tree) and the build's identity digest for
  acceptance (`accept_build()`), so a gate's ignored output written between the build gate and the
  landing could move the digest and stale a passed acceptance check.
- **The arbiter can keep a "no test" finding a checks.md check already proves (nit 2026-12-14-32).**
  `plugins/factory/agents/arbiter.md` (line ~56) keeps a change when "a requirement it names really
  has no code or no test", with no exemption for a requirement only a revert could fail and that
  `checks.md` proves; the code reviewer's and approver's briefs already carry that clause.

## Outcome

- `train --begin` records each far-behind change's pre-move commit and undo in the train state
  before it moves the branch, so a crash part way leaves a record a rerun or `--stop` can use, and
  an ejection or stop returns the change to where it was before the move; a test kills the step
  between the move and the state write and shows the record is there and the undo restores the
  original commit.
- The gate's tree compare and `accept_build()`'s digest leave out a path the base branch ignores,
  by the same rule as `_unlanded()`, so ignored gate output never changes either; a path the base
  doesn't ignore counts as today; a test shows an ignored file written after the build leaves the
  digest and the compare unchanged.
- `arbiter.md` carries the same clause the code reviewer's and approver's briefs do: a requirement
  only a revert could fail, proved by a `checks.md` check, is not "no test"; the briefs' shared
  wording is pinned where the others are.
- `./check.sh` passes.
- **Moves O3:** fewer landings stopped or mis-restored, and fewer rework rounds on findings already
  covered.

## Affected

- **Area:** the factory's landing train and its arbiter.
- **Files & components:** `plugins/factory/scripts/landing.py` (`_bring_up_behind()`,
  `cmd_train()`'s begin), `plugins/factory/scripts/factory.py` (`_tree_hashes()`, the gate's
  compare, `accept_build()`), `plugins/factory/agents/arbiter.md`, and tests.
- **Downstream:** every landing and every review round.
- **Contracts:** `landing.py` is on `[review] sensitive`; `fresh` moves only the change's own
  branch and prints its undo; records are written by the script and vouched; the agents' briefs
  share their wording where a test pins it.

## Constraints

- No file is deleted; an ignored path is only not counted.
- The train state stays in the git common dir; nothing new goes in a tree.

## Open questions

- None.

## Approach

In `train --begin`, write each far-behind change's pre-move commit (and `fresh_branch()`'s undo)
into the train state before calling the move, and take `pre` from it; a test interrupts between the
move and the write. Route the gate compare and `accept_build()`'s digest through the same base-ignore
filter `_unlanded()` uses, with a test. Add the `checks.md` clause to `arbiter.md` in the code
reviewer's words, and extend the brief-wording test that pins the others.
Nits taken in: 2026-12-17-13, 2026-12-17-12, 2026-12-14-32.
