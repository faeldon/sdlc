---
id: 554
slug: retro-setup-drop-through-pr
tier: 2
impact: minor
stage: shipped
created: 2026-12-24
opened: 2026-12-24T13:58Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-24-22
depends_on: []
serves: [O2]
origin: self
---

# 554 — The retrospective and setup's commit go through a pull request, and a drop records on its issue

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Where the base branch's `[git] land` is `"pr"`, a change and a release reach the base branch only
through a pull request GitHub merges (`_close_pr()` and `_release_pr()` in `scripts/closing.py`).
Three other commands still commit straight onto the local base branch, and no pull request carries
what they commit:

- `sdlc.py retro-commit` (`scripts/retro.py`, `cmd_retro_commit()`), the `Retrospective
  YYYY-MM-DD` commit holding the direction doc, the product doc's outcome lines, the register's new
  seeds and re-rank, and the report;
- `sdlc.py setup-commit` (`cmd_setup_commit()`), setup's one commit of what it wrote;
- close's record of a dropped change, the `Drop NNN-slug` merge (`_drop_record()`), which a
  protected base branch can't take either.

`docs/REFERENCE.md`'s *Landing through a pull request*, *Its limits*, names them: the base branch
the remote protects never takes them, so the person either pushes them by hand where the remote
allows it, or sets them aside with `git branch` and `git reset --keep`, and a retrospective's seeds
set aside that way are out of the register until someone brings them back. The next retrospective
reads its window from the newest `Retrospective` commit on the base branch's first-parent line, so
one that never reached the remote's base is a boundary nobody else sees, and a teammate's
retrospective counts the same window again. `/sdlc:idea`, `/sdlc:bug` and `/sdlc:triage` commit
there too, but they need no commit once the register is on GitHub issues (2026-12-24-18); these
three still will.

## Outcome

- Where the base branch's `[git] land` is `"pr"`, `/sdlc:retro` and `/sdlc:setup` each propose
  what they commit as a pull request of its own, on a branch of its own, as release does, and a
  later run finishes it once GitHub has merged it by rebase: never merging, approving or forcing
  anything onto the base branch.
- In that mode a drop's close makes no commit: it archives the change to its issue, closed as not
  planned with its reason, keeps the branch's tip under `refs/sdlc/dropped/<NNN-slug>`, and then
  removes the worktree and branch.
- Each has a record in the git common dir saying how far it got, and a question the script words
  (`asks`), so one yes covers the later runs unless what it named changed, and a rerun proposes
  nothing twice.
- A retrospective's boundary is its commit as GitHub merged it, so `retro`, `retro-commit` and the
  follow-through read the same window on every machine, and two teammates' retrospectives proposed
  at once are told apart, not counted twice.
- With `land = "local"`, every one of the three commits exactly as today, byte for byte.
- *Its limits* in `docs/REFERENCE.md` no longer lists setup, a retrospective or a `Drop`, and
  `pr-check` no longer warns about them.
- **Moves O2:** in a repo landing through pull requests, no retrospective, setup or drop has to
  be set aside off the base branch, so none of their register entries or direction edits can be
  lost that way.

## Adds or removes

Adds a pull-request path to two commands, built on the one release already has (its record,
branch, lease and finish), a drop path with no commit, recorded on its issue and a kept ref, and
removes three lines from *Its limits*. Removing something underneath wouldn't do instead for the
two: the retrospective's window and the setup record rest on their commits, so they must reach the
base branch, and in this mode only a pull request takes them there. A drop's record changes no
files, so its issue and a local ref keep it instead of a pull request nobody needs to review.

## Affected

- **Area:** landing through a pull request, the retrospective, setup and drop.
- **Files & components:** `scripts/closing.py` (`_release_pr()`'s machinery, `_drop_record()`,
  `_push_change()`), `scripts/retro.py` (`cmd_retro_commit()`, the window's boundary),
  `scripts/sdlc.py` (`cmd_setup_commit()`, `pr-check`), `scripts/run_records.py` (a lifecycle
  table for each, beside `RELEASE_LIFECYCLE`), `skills/retro/SKILL.md`, `skills/setup/SKILL.md`,
  `skills/close/SKILL.md` and `pull-request.md`, `skills/drop/SKILL.md`, `docs/REFERENCE.md`,
  `AGENTS.md` (*Only the named steps push*, *Retrospectives*, *Setup*, *Dropping*).
- **Downstream:** every repo with `land = "pr"`, and its teammates' retrospectives, which read the
  base branch's history; the board and `status`, which show a proposal waiting.
- **Contracts:** only the named steps push (`_push_change()` is the one forced push, today only
  for a change's branch and `sdlc-release`); the WAITs of retro, setup, close and drop; the
  retrospective's boundary (only `cmd_retro_commit` writes it); `setup-commit` writes only what
  `setup_writable()` allows; the base branch is never written in a git call by name; the
  lifecycle tables declare every state and guard.

## Constraints

- Nothing is merged, approved or reviewed by the plugin; it never pushes the base branch in this
  mode, and every push names in its lease the commit it expects.
- With `land = "local"`, nothing changes.
- A rerun resumes and never proposes or records anything twice.
- The register still never rides on a change's branch; a retrospective's register edits ride only
  on its own pull request, whole.
- The factory still refuses pull-request mode (2026-12-24-24 changes that, not this).

## Open questions

- ~~One branch name per kind, or one per run?~~ Resolved: per run for a retrospective and setup
  (`sdlc-retro-<date>-<hex>`, `sdlc-setup-<hex>`), so teammates' never collide (spec R3).
- ~~Does a drop's record need a pull request at all?~~ Resolved: no; in PR mode it is recorded on
  its issue, closed as not planned, with its tip kept under `refs/sdlc/dropped/<NNN-slug>` (spec
  R21–R23).
- ~~Should a proposed retrospective block a second one on the same machine?~~ Resolved: yes, as a
  release does, until its pull request is closed (spec R11).
- ~~How does the next window treat a teammate's open one?~~ Resolved: it bounds nothing until it
  merges, and `retro-commit --check` lists it (spec R20).
