---
id: 555
slug: factory-lands-through-prs
tier: 2
impact: minor
stage: shipped
created: 2026-12-24
opened: 2026-12-24T14:05Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-24-24
depends_on: [553]
serves: [O3]
origin: self
---

# 555 — The factory lands through pull requests

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Where the base branch's `[git] land` is `"pr"`, the factory lands nothing.
`pr_mode_refusal()` in `plugins/factory/scripts/landing.py` reads the key from the base branch's
committed `.sdlc/config.toml`, and `land-check`, `land`, `land --close`, `train --begin` and
autopilot's `--preview` and `--begin` all refuse with `PR_MODE`'s sentence: land each change by
hand, `/sdlc:ship NNN`, then `/sdlc:close NNN`. `docs/REFERENCE.md`'s *Landing through a pull
request*, *Its limits*, says the same: "The factory doesn't land this way."

So a repo that built with the factory and then turns on pull requests (the common case the person
named: a project that starts solo and later lands through GitHub) loses the landing on the day it
switches. Every factory change then needs a session in its own worktree to ship it and another
step to close it, each with its own question, where one `/sdlc-factory:land` question covered a
whole batch; the train's stacking, its one gate at the tip, its bisection and its conflict resolver
are all unused; and autopilot can't run there at all. Close already knows how to propose a change
and finish it once GitHub merges it by rebase (`_close_pr()` in `scripts/closing.py`), so the
factory is the only path left that can't.

## Outcome

- Where the base branch's `[git] land` is `"pr"`, `/sdlc-factory:land` takes a batch behind its
  one question as it does today: each change is committed in its worktree through `sdlc.py ship`,
  and proposed through close's own pull-request path, never by a copy of it, and a later run of the
  train finishes each change once GitHub has merged it, through `sdlc.py close`.
- `pr_mode_refusal()` and `PR_MODE` are gone, and *Its limits* no longer says the factory doesn't
  land this way.
- The plugin still never merges, approves or reviews a pull request, and the factory never pushes
  the base branch. A change's `Sdlc-Landed:` line still says who approved its landing (`person`,
  `auto` or `autopilot`), never the GitHub reviewer.
- The train's rules hold in this mode as they do locally: a change is gated before it is proposed,
  a resolved conflict is reviewed again before it lands, and a change at fault is put back with its
  undo. What GitHub's own checks or a teammate's review add is GitHub's, never read as the gate.
- With `land = "local"`, the factory lands exactly as today.
- **Moves O3:** a factory change in a repo landing through pull requests reaches its pull request
  behind the one landing question, not two hand-run steps per change, so the stops per factory
  change there fall to those of a local landing, plus the merge on GitHub.

## Adds or removes

Removes `pr_mode_refusal()`, `PR_MODE` and their six callers, and adds a pull-request path to the
train: proposing each change and waiting for and finishing each merge, built on close's
(`_close_pr()`, its record and `run_records.proposal_state()`). Removing the refusal alone wouldn't
do: the train closes by fast-forwarding the local base branch, which a repo landing through pull
requests never moves by hand.

## Affected

- **Area:** the factory's landing (the train, `land`, `land-check`) and autopilot, in a repo
  landing through pull requests.
- **Files & components:** `plugins/factory/scripts/landing.py` (`pr_mode_refusal()`, `land
  --close`), `plugins/factory/scripts/train.py` (`TRAIN_LIFECYCLE`'s steps, `--begin`, `--run`),
  `plugins/factory/scripts/autopilot.py`, `scripts/run_records.py` (`TRAIN_LIFECYCLE`,
  `MEMBER_LIFECYCLE`, `PROPOSAL_LIFECYCLE`), `scripts/closing.py` (only as close's path is called),
  `plugins/factory/skills/land/SKILL.md` and its `resume.md`, `plugins/factory/skills/autopilot/`,
  `plugins/factory/README.md`, `docs/REFERENCE.md`, `AGENTS.md` (*Landing through a pull request*,
  *The factory*, *Autopilot*).
- **Downstream:** every repo with the factory enabled and `land = "pr"`, its teammates who review
  those pull requests on GitHub, the board and `status`, which show a train waiting on a merge.
- **Contracts:** the factory commits only through `sdlc`'s own `ship` and `close` (`landing.py` is
  the one place it commits); only the named steps push (`_push_change()`, the one forced push, for
  a change's own branch); the plugin never merges or approves a pull request; `Sdlc-Landed:`'s
  three values; the landing's WAIT, which approves itself only with no risk signal; autopilot's
  bounds and holds; the lifecycle tables declare every state and guard.

## Constraints

- Nothing is merged, approved or reviewed by the plugin, and the base branch is never pushed in
  this mode.
- The factory never copies close's or ship's code: it calls `sdlc.py`'s own, of its own version.
- A train stopped or killed while it waits resumes from its records, and never proposes or closes
  anything twice.
- Autopilot never lands what a guard holds, and in this mode it lands nothing a person hasn't
  covered by its run's one yes.
- With `land = "local"`, nothing changes.

## Open questions

- ~~One pull request per change, stacked, or one change at a time?~~ Resolved: one at a time, in
  the train's order, each proposed onto the base once the one before has merged and been finished
  (spec R3, R6).
- ~~Where does the train's gate run?~~ Resolved: once at the tip before anything is proposed, and
  again only when the base moved under the train by something other than its own merged change,
  counted against `[land] moves` (spec R5, R8, R13).
- ~~How does the train wait for a merge?~~ Resolved: a bounded loop, every 60 seconds for up to an
  hour, then a `wait` stop a later `/sdlc-factory:land` resumes; `status` shows it, never finishes
  it (spec R10).
- ~~What does autopilot do while a pull request waits?~~ Resolved: it goes on building, starts no
  second train, and leaves the waiting one for the person at its end (spec R20).
- ~~What does the landing's question say it approves?~~ Resolved: proposing each change in order
  and finishing each once GitHub merges it, deploy and cleanup included (spec R3, R7).
