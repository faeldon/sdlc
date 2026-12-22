---
id: 527
slug: land-through-a-pull-request
tier: 2
impact: minor
stage: shipped
created: 2026-12-22
opened: 2026-12-22T07:20Z
updated: 2026-12-22
shipped: 2026-12-22
idea: 2026-12-21-6
depends_on:
serves: [O2, O3]
origin: self
---

# 527 — Close can land a change through a pull request

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`/sdlc:close` lands a change one way only: it fast-forwards the local base branch to the change's
commit, makes the `Close NNN-slug` commit on it, and pushes the base branch when `git.push` names
close (`cmd_close()` and `_push()` in `scripts/closing.py`). A team that reviews through pull
requests can't use that. Its base branch is protected, so the push is refused, and it wants a
teammate's approval and its own CI on a PR before anything reaches the base branch. Today such a
team has to land by hand outside the plugin: it pushes the branch, opens a PR, merges it on GitHub,
and then has no `Close` commit on the base branch's first-parent line. `closed_changes()`, release,
retro and metrics all read that line, so the change is lost to all of them.

The register entry (2026-12-21-6, first filed as 2026-10-24-6) asked for "an opt-in way of landing,
not a default". The design discussion of 2026-12-22 settled its shape, and the notes beside this
intent hold the reasoning. The person asked for this first phase to ship alone, "carefully so we
don't introduce a lot of rework", and to be built supervised, never by autopilot.

## Outcome

- With `[git] land = "pr"` on the base branch, close's first run behind its WAIT does five things.
  It makes the `Close` commit on the change's own branch, pushes that branch, opens a PR whose body
  carries the intent and `Closes #N`, turns on GitHub's auto-merge with the rebase method only, and
  records that the change is proposed. Ship is unchanged and still never pushes.
- A later close run reads the PR back through the tracker.
  - Open: the change waits on review, which is never a failed close.
  - Merged: close fast-forwards the local base branch to the remote and checks that the base
    branch's first-parent line holds the change's commit and then its `Close` commit. It moves the
    branch ref to the merged commit once the trees are equal, and finishes as today: deploy,
    cleanup, worktree and branch removal. Nothing is forced.
  - Closed unmerged: close offers `/sdlc:drop`.
- A PR whose base moved under it, because another PR merged first, is brought up to date on the
  next run. Close drops the `Close` commit, rebases the change's commit, makes the `Close` commit
  again on the new base, and pushes the change's own branch with `--force-with-lease`. That is the
  one forced push the plugin makes, for that branch alone.
- The plugin never approves or merges a PR itself.
- The tracker gains `propose` and `proposal`, and core still never calls `gh`.
- The factory's land and autopilot refuse PR mode, naming `/sdlc:close`.
- A read-only check lists what a repo needs before switching to PR mode, and REFERENCE.md says how
  to switch.
- `/sdlc:status` and the board show a proposed change as waiting on review, with its PR's link, from
  the local record alone.
- `land = "local"`, the default, behaves exactly as today, and the existing close, push and
  adoption tests pass unchanged.
- **Moves O2:** a team landing through PRs loses no change's record. Each landed change has its
  `Close` commit on the base branch's first-parent line, and release, retro and metrics count it as
  they count a local landing.
- **Moves O3:** landing through a PR adds no stop beyond close's own question. The person answers
  close's WAIT once, and GitHub merges once the team's rules pass.

## Adds or removes

It adds a second landing mode to close. Changing what is underneath would not do instead: a
protected base branch refuses the push close makes now, and only a PR can carry the change past it.
It adds two tracker methods, a config key and its prerequisites check, a leased push of the
change's own branch, and refusals that keep this phase narrow. It removes nothing, and the local
mode stays the default.

## Affected

- **Area:** close and its push; the tracker interface and the GitHub tracker; config; status and
  the board's Landing line; the factory's land and autopilot, which refuse the mode.
- **Files & components:** `scripts/closing.py` (`cmd_close()`, its steps, `_push()`,
  `_push_plan()`), `scripts/sdlc.py` (`load_config()`, `CONFIG_KEYS`, the prerequisites check,
  `status`), `scripts/trackers/github.py`, `scripts/trackers/command.py`, `scripts/board.py`,
  `plugins/factory/scripts/landing.py` and `autopilot.py` (the refusal), `skills/close/SKILL.md`,
  `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` (*Writing a tracker*), `AGENTS.md`, and the
  lifecycle tables that open change 523 adds, for the PR's own lifecycle.
- **Downstream:** every host's close, which must not change while `land` is unset; the readers of
  the first-parent line (`closed_changes()`, release, retro, metrics); a host's own trackers, which
  gain two optional methods; teams whose CI deploys on merge.
- **Contracts:** `Only the named steps push` (a new forced push, of the change's own branch only);
  `The base branch: git.base` (no git call names `main`); closing's resumable steps and
  `_main_lock()`; the `Close` commit's first parent being the change's commit; `Mechanism vs.
  policy` and trackers (core never calls `gh`); `Writes before a WAIT`; and the `[review]
  sensitive` paths `closing.py` and `landing.py`.

## Constraints

- `land = "local"` is untouched. With the key unset, close's behaviour, output and tests are
  exactly as today.
- No merge commit and no squash on the base branch. Rebase-merge alone keeps the first-parent line.
- No push is forced except the leased push of the change's own remote branch. Never a stash, a
  merge of the base branch into the change, or GitHub's "update branch".
- Everything resumes on a rerun. A failed push or GitHub call is a reported state, never a lost
  change, and nothing is filed twice.
- Nothing about the host leaves the repo but what the PR's body holds, which core renders and the
  WAIT shows.

## Open questions

- ~~Which step reads the PR's state for status and the board without a network call: a record in
  the git common dir that close writes, as the deploy record is?~~ Resolved: yes, a record in the
  git common dir, `sdlc-proposals.json`, written by close and read by status and the board (spec
  R26, Design *The record*).
- ~~What does close do with a merged PR whose shape is wrong (a squash or merge commit slipped
  through)? Does it refuse with a way on, or record it as unmeasured?~~ Resolved: it refuses to
  call it landed and says release, retro and metrics won't count it; `close NNN --unrecorded`
  finishes the tidying (spec R20).
- ~~How does `proposal()` report a PR whose auto-merge GitHub refused (a repo setting, or a check
  that can never pass), and what does close then tell the person?~~ Resolved: `auto_merge: false`
  with GitHub's reason; close reports it and says to use *Rebase and merge* on GitHub, and only
  reports the checks' state (spec R5, R15).
- ~~Do the PR lifecycle's states (none, proposed, stale, merged, closed) and guards fit 523's tables
  as they land, or does this change add a table of its own?~~ Resolved: one more table in 523's
  shape, `PROPOSAL_LIFECYCLE`, and one new row in the stage table (spec R27).
- ~~How is the real trial on a scratch GitHub repo written into Verification, as a check only a
  person runs?~~ Resolved: as eight steps in Verification, marked as the person's.
