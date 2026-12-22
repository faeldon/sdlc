---
id: 534
slug: release-through-a-pull-request
tier: 2
impact: minor
stage: shipped
created: 2026-12-22
opened: 2026-12-22T13:23Z
updated: 2026-12-23
shipped: 2026-12-23
idea: 2026-12-22-15
depends_on:
serves: [O2]
origin: self
---

# 534 — Release lands through a pull request when the repo lands changes that way

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

527-land-through-a-pull-request taught `/sdlc:close` to land a change through a pull request when
the base branch's `[git] land` is `"pr"` (`_through_pr()` in `scripts/closing.py`), so a team that
protects its base branch can still land changes. Release can't follow. `cmd_release()` in
`scripts/sdlc.py` commits the version bump (`Release X.Y.Z`) on the base branch in the main
checkout and tags it there, and `_push_plan()` pushes the base branch and the tag together. On a
protected base branch that push is refused, so a PR-mode repo can land every change and still
can't cut a release, short of someone pushing past the protection by hand. And if the bump commit
ever reached the remote another way, by a squash or a merge commit, the local tag would name a
commit the base branch never holds.

Release's reading is fine as it is: `unreleased()` reads the impacts and the notes from the base
branch's first-parent line of `Close` commits, and none of that changes. What a PR-mode repo needs
is a different last step: the bump on a branch of its own, proposed as a pull request, and the
tag made only once GitHub has merged it, on the commit the base branch then holds.

## Outcome

- With `[git] land = "pr"` on the base branch, `/sdlc:release` commits the bump on a release
  branch of its own (never on the base branch), pushes that branch alone, and opens its pull
  request through the tracker's `propose()`. It makes no tag yet, and says so.
- A later `/sdlc:release` reads the pull request's state, as close reads a change's
  (`run_records.proposal_state()` and the tracker's `proposal()`). Once GitHub has merged it by
  rebase or fast-forward, release brings the local base branch up to the merged commit, tags that
  commit, pushes the tag, and removes the release branch. While it waits, it says the pull
  request is open, and makes nothing.
- The tag always names a commit the base branch holds. A pull request merged by squash or with a
  merge commit is refused with a way on, as close refuses one, and nothing is tagged.
- A test proves each path against a fake tracker: proposing, waiting, finishing, and refusing a
  squash merge. `/sdlc:publish` and the plugin's own release in this repo behave exactly as today
  with `land = "local"`.
- `release --check` and the skill's question say which path a release takes, so a yes names a
  pull request, not a push to the base branch.
- **Moves O2:** a team that protects its base branch releases without pushing past the
  protection, and no tag ever names a commit the base branch doesn't hold.

## Adds or removes

It adds a second ending to release, the PR path, chosen by the same `[git] land` key close reads,
and a record of a release in flight, like close's `PROPOSALS`. Nothing underneath would do it
instead: the tag has to wait for GitHub's merge, which only a later run can see. The plugin never
merges or approves the pull request, as for a change.

## Affected

- **Area:** release and its question; the GitHub tracker's `propose()` and `proposal()`; the
  pull-request record.
- **Files & components:** `scripts/sdlc.py` (`cmd_release()`, `_release_refusals()`,
  `unreleased()` read only); `scripts/closing.py` (`_push_plan()`, `_through_pr()`, the record and
  readers close's PR path already has, wherever release can reuse them);
  `scripts/trackers/github.py` (`propose()`, `proposal()`); `scripts/run_records.py`
  (`PROPOSAL_LIFECYCLE`, `proposal_state()`, if a release proposal gets its own states);
  `skills/release/SKILL.md`; `docs/REFERENCE.md` (*Releases* and *Landing through a pull
  request*); the release tests.
- **Downstream:** teams with `[git] land = "pr"`; anyone installing from a tag; `/sdlc:publish`,
  which reads the tag; `retro`, which reads `Release` commits as boundaries.
- **Contracts:** `[review] sensitive` paths (`scripts/closing.py`, `scripts/trackers/github.py`);
  only the named steps push (`_push()` never forced, and `_push_change()` the one lease-forced
  push, its own branch alone); core never calls `gh`; the plugin never merges or approves a pull
  request; `_release_refusals()` refusing a dirty main checkout, which keeps the release commit to
  what release changed; a `RETIRED_KEYS` entry if a key is renamed.

## Constraints

- `land = "local"` behaves exactly as today, this repo's own releases included.
- No force push of the base branch or a tag; the release branch's push is the only new push, and
  never forced unless with a lease naming the exact commit expected, as `_push_change()` does.
- A tag is never made on a commit the base branch doesn't hold.
- The existing release, publish and close tests pass unchanged.

## Open questions

- ~~Does a release proposal share close's `PROPOSALS` record and `PROPOSAL_LIFECYCLE`, or get its
  own record?~~ Resolved: its own record, `sdlc-release.json`, and `RELEASE_LIFECYCLE`, reading the
  pull request through `proposal_state()` (spec R20).
- ~~What is the release branch named (`release-X.Y.Z`?), and what happens when another change lands
  on the base branch while the release waits: rebase the bump, or refuse and ask for a new
  release?~~ Resolved: always `sdlc-release`; the bump is remade on a moved base unasked when the
  plan is the same, and asks again when it changed (spec R3, R9, R12).
- ~~Does `/sdlc:publish` need to wait for the tag, or is publishing a PR-mode release only possible
  once the finishing run has tagged it?~~ Resolved: publish already refuses without a tag; in PR
  mode it may push a tag once the base has moved past it (spec R21).
