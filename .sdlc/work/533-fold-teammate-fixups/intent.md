---
id: 533
slug: fold-teammate-fixups
tier: 2
impact: minor
stage: shipped
created: 2026-12-22
opened: 2026-12-22T13:21Z
updated: 2026-12-23
shipped: 2026-12-23
idea: 2026-12-22-13
depends_on:
serves: [O3]
origin: self
---

# 533 — Close takes a teammate's fixups on a change's pull request into its commit

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

527-land-through-a-pull-request lands a change through a pull request when the base branch's
`[git] land` is `"pr"`. Its spec left a teammate's fixups out of scope, as its own change. On a
team, a reviewer often pushes a small fix straight to the change's pull request branch rather than
asking for one. Today close refuses that branch: `_foreign_commits()` in `scripts/closing.py`
finds a commit on the remote branch that close didn't push (neither the proposal record's
`close` nor its `pushed`), lists each by author and subject, and tells the person to bring what
they want into the worktree by hand, ship it again, force the remote branch back themselves with a
`--force-with-lease` command, and close again. `_wait()` and the push after a refresh refuse the
same way. So the commonest review on a team, "I pushed a fix", costs the person four manual steps,
one of them a forced push they type themselves.

The refusal guards something real. A pull request must still hold exactly one change commit and its
`Close`, the shape `closed_changes()` and `_change_base()` read (`Sdlc-LandedVia` counts back from
the `Close`), and close never overwrites a commit it didn't write without the person saying so.

## Outcome

- When the change's remote branch is ahead of what close pushed, and holds only commits on top of
  it (a fast-forward from the record's `pushed`), close fetches them, folds them into the change's
  own commit in its worktree, regenerates the `Close` commit, and pushes the branch through the one
  lease-forced push it already has (`_push_change()`), the lease naming the exact remote tip it
  fetched. The pull request again holds one change commit and its `Close`.
- The question close asks names each folded commit, by author and subject, before the yes; nothing
  is folded without it. A rerun whose remote tip moved again since the question asks again.
- A remote branch that has diverged from what close pushed (a rebase or a force push by someone
  else), or whose new commits touch the change's own folder, is still refused as today, with the
  same way on.
- The folded commit keeps the change's message and `Sdlc-*` trailers, and records each folded
  commit's author (a `Co-authored-by:` line for a person, never one naming an agent), so a fixup's
  author stays credited.
- Tests prove each path against a fake remote: a fast-forward fold, a diverged refusal, a fixup to
  the change's folder refused, and a remote that moved between the question and the fold.
- `land = "local"` behaves exactly as today.
- **Moves O3:** a teammate's fix on a pull request costs the person one yes, not four steps and a
  forced push typed by hand.

## Adds or removes

It adds a fold step to close's PR path and turns one of `_foreign_commits()`'s refusals into a
question. It removes the manual recovery the refusal asks for in the common case. Nothing
underneath would do it instead: GitHub can't fold commits, and a merge of the fixup would break the
one-commit shape every reader of history needs.

## Affected

- **Area:** close's PR path: the refresh, the wait and the finish; its question.
- **Files & components:** `scripts/closing.py` (`_foreign_commits()`, `_proposal_refusals()`,
  `_wait()`, the refresh and push after it, `_push_change()`, `_question()` and `_covered()`);
  `scripts/run_records.py` (`PROPOSAL_LIFECYCLE`, `proposal_state()`) if a fold is a state of its
  own; the `PROPOSALS` record; `skills/close/pull-request.md`; `docs/REFERENCE.md` (*Landing
  through a pull request*); the PR-mode close tests.
- **Downstream:** teams with `[git] land = "pr"`; reviewers who push to a change's branch;
  `closed_changes()`, `_change_base()`, metrics and `retro`, which read the change's commit.
- **Contracts:** `[review] sensitive` (`scripts/closing.py`); only the named steps push, and
  `_push_change()` is the one forced push, its own branch alone, with a lease naming the exact
  commit expected; every git step close takes is one git refuses when something would be lost;
  nothing public names the agent (a `Co-authored-by:` line names people only); never a merge of
  the base branch into the change's branch.

## Constraints

- Nothing is folded without the person's yes, and never a commit the question didn't name.
- A diverged remote branch is never overwritten.
- No new push beyond `_push_change()`'s lease-forced push of the change's own branch.
- The existing close, push and adoption tests pass unchanged.
- It edits the same code as the PR hardening seed group (2026-12-22-19's, its `--unrecorded` and
  refresh fixes), so it should land after that one, or be stacked on it by the train.

## Open questions

- ~~Does a fixup that touches the change's own folder (its `intent.md`, `spec.md`, a review record)
  get refused, or folded like any other?~~ Resolved: refused, and so is any fixup under
  `.sdlc/work/` (spec R6).
- ~~Is `Co-authored-by:` the right credit, or does the folded commit list the fixups in its body
  instead?~~ Resolved: `Co-authored-by:`, once per author, never for an agent (spec R7, R8).
- ~~Does the fold re-run the change's acceptance checks and the gate on the folded tree before the
  push, since a reviewer's fix was never gated here?~~ Resolved: no; the question says the fixups
  weren't gated or reviewed here, and the pull request's own checks run on the pushed branch (spec
  R2, Design).
