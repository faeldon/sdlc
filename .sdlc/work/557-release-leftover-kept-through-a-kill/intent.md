---
id: 557
slug: release-leftover-kept-through-a-kill
tier: 1
impact: patch
stage: shipped
created: 2026-12-24
opened: 2026-12-24T14:21Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-24-9
depends_on: []
serves: [O3]
origin: self
---

# 557 — A release proposal killed before its record still knows its leftover commit for its own

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Where a release lands through a pull request, a proposal closed unmerged can leave release's own
commit on the remote's `sdlc-release` branch. With no release record left, `_forget_release()` in
`scripts/closing.py` keeps `refs/sdlc/proposed/sdlc-release` on that commit, and
`_release_foreign()` reads the ref as what says the leftover is release's own, so the next
proposal may replace it (543).

That next proposal, in `_make_release()`, moves the ref to its new commit first and writes the
record (`_save_release()`, whose `pushed` names the leftover) after. Killed between the two, the
run leaves no record and a ref that names the new commit, so nothing says the leftover is
release's own any more: the next `/sdlc:release` refuses it as a commit release didn't push, with
the command that removes it from the remote. Nothing is lost or overwritten, but the person is
stopped by a refusal for release's own commit, and told to delete it by hand (seed 2026-12-24-9,
left by 543).

## Outcome

- A proposal that replaces a leftover commit, stopped at any point between making its commit and
  writing its record, leaves the next run knowing the leftover for release's own: that run goes on
  and replaces it, as one never stopped does, and refuses nothing.
- A rerun that finds its commit already made, or its ref not yet moved, finishes it without making
  a second commit or a second pull request.
- A commit on `sdlc-release` that release never pushed is still refused, with its command, as
  today.
- **Moves O3:** a killed release proposal no longer stops the next one with a refusal the person
  has to clear by hand.

## Adds or removes

Changes the order of two writes in `_make_release()`, or what the first records, and what a rerun
reads of them. Removing something underneath wouldn't do instead: the ref and the record are both
what tells release's own commit from another's, and either may be the only one left by a kill.

## Approach

In `scripts/closing.py`, make the record say the leftover is release's own before
`refs/sdlc/proposed/sdlc-release` is moved off it: write the record (its `pushed`, the leftover,
and the new `commit`) under `_main_lock()` before the `update-ref`, and have the run after a kill
that finds the record's `commit` with the ref not on it move the ref there, rather than make the
commit again; or keep the order and have `_release_foreign()` also take the commit the ref's
reflog names before it, whichever is smaller and keeps the record the one reader of what release
pushed. Keep `RELEASE_LIFECYCLE` in `scripts/run_records.py` as the one place a state is
declared: add none unless the fix needs one.

Test it in `tests/test_pull_request.py` beside 543's tests of a leftover, on the bare remote and
fake `gh` there: kill the proposal at each point between the commit and the record (a stand-in
for `_save_release()` that raises, and one for the ref's update), then run release again and
assert it replaces the leftover with no refusal, one commit and one pull request; and assert a
commit release never pushed is still refused. Run
`uv run --group dev pytest tests/test_pull_request.py -q`.
