---
id: 590
slug: retro-reads-the-issue-register
tier: 2
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T02:55Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-24-20
depends_on:
serves: [O4]
origin: self
---

# 590 — Retro reads the issue register's history

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Since 558, a repo can keep its register on GitHub issues (`[register] backend = "issues"`). The
retrospective still reads every part of the register's past from git, so it miscounts on such a
repo. What it reads now is listed below; the backend's present (`inbox_entries()` through
`register_of()`) is already right.

What the retrospective reads from git:

- **Retired bugs and triage verdicts:** `bugs_retro()` (`scripts/retro.py`) counts them from the
  `Sdlc-Retired:` and `Sdlc-Triaged:` trailers on the base branch's first-parent commits. On
  issues, a retirement makes no commit: `register_github._retire()` marks the entry's comment
  retired and closes its issue. A triage verdict is a comment there (`_verdicts()`). So the
  retired-by-reason figure and the triage counts read zero.
- **Retired seeds:** `retired_entries()` (`scripts/sdlc.py`) walks `Retire` subjects. It feeds
  `_seed_follow()`, which classes last retrospective's seeds as done, dropped, carried or
  vanished, and `_milestone_verdicts()`. On issues, a retired seed reads as `vanished`.
- **The register as it was:**
  - `_register_at()`, behind the themes and work-mix views, reads `.sdlc/work/inbox.md` at a
    change's base;
  - `_seed_follow()` reads it at the last retrospective's commit;
  - `_bug_texts_at()` reads it at a fixing change's commit, for each escaped bug's text.

  On issues there is no such file, so the views read empty, the follow-through lands in `missing`,
  and an escaped bug's text can't be matched against its review's findings.
- **Dropped changes:** `dropped_changes()` reads the `Drop NNN-slug` commits. Since 554, a change
  dropped where `[git] land` is `"pr"` makes no commit (`closing._close_apart()`). Its issue is
  closed as not planned, holding its reason and the stage it reached. Every reader of
  `dropped_changes()` misses it:
  - `dropped_cost()`, the cost view;
  - `_intent_follow()`;
  - the closed-or-dropped lookup;
  - the hosts' reading.

  Its time and tokens were never measured, since those live on a `Drop` commit. Counting it as
  zero would understate what drops cost.

An issue register is also team-wide: a teammate files, retires and fixes on the same issues. The
issues' own events are the only record of that, and no reader looks at them.

A repo that moves its register partway through (2026-12-24-21's `register --to github`) needs
both readings: git for the windows before the move, and the issues after. Nothing says where one
reading ends.

While retro is being reworked here, nit 2026-12-26-12 goes with it: `_pipeline()` and the escape
rate's `by_panel` (`bugs_retro()`'s `panel_of()`) each read a closed change's
`run_records.pipeline_counts()` themselves. They should read it once per retrospective and share
it.

## Outcome

- **On issues, the retrospective's register figures come from the issues:**
  - entries filed, by kind;
  - entries retired, by reason;
  - bugs fixed and escaped;
  - triage's verdicts.

  Each is read team-wide from the issues and their events, over the same window the
  retrospective already uses. A test with a fake tracker shows each figure counted from issue
  events, with no `inbox.md` in history.
- **The follow-through classes from the issues:** last retrospective's seeds, and each
  milestone's grouped seeds, are classed from the issues. A seed retired there reads `dropped`,
  never `vanished`.
- **Drops through a pull request are counted** from the change's issue, closed as not planned:
  its reason and the stage it reached. The cost and follow-through views count them. Their time
  and tokens read `unrecorded`, never zero.
- **A register that moved partway is read both ways:** git before the move, the issues after.
  The report says the date it switched. A window wholly before the move reads only git.
- **A file register reads exactly as today.** Same figures, same report, and no network call.
- **An unreadable GitHub is said, never zeroed:** when GitHub can't be read (no `gh`, signed
  out, rate-limited), each figure that needed it says so, `unmeasured` with the reason, never 0.
- Each closed change's `pipeline_counts()` is read once per retrospective and handed to both
  `_pipeline()` and the escape rate's `by_panel`; the figures are unchanged.
- **Moves O4:** a team on the issue register gets a retrospective whose register figures it can
  act on, not one that silently reads them as zero.

## Adds or removes

It adds a reading of the register's history to the GitHub tracker. That means issue events and
comment edits, through the tracker, since core never calls `gh`. It adds one place in retro that
asks the register's backend for its history, where today five readers each walk git on their own.

Removing something underneath wouldn't do instead. On issues the history isn't in git at all,
and the one record of a teammate's retirement or of a drop through a pull request is on GitHub.
The git walks stay, for a file register and for the windows before a switch.

## Affected

- **Area:** the retrospective (`scripts/retro.py`) and the register's backends.
- **Files & components:**
  - **Retro:** `scripts/retro.py`: `bugs_retro()`, `_seed_follow()`, `_register_at()`,
    `_bug_texts_at()` and the dropped-change readers.
  - **Core:** `scripts/sdlc.py`: `retired_entries()`, `dropped_changes()` and
    `_milestone_verdicts()`.
  - **The register backends:** `scripts/register_github.py` and `scripts/register_file.py`.
  - **The tracker:** `scripts/trackers/github.py`.
  - **Tests and docs:** the tests for each, and `docs/REFERENCE.md` (*Retrospectives* and *A
    retrospective's window*).
- **Downstream:** the retrospective's report and its insight agents' figures. On the plugin's own
  repo, the hosts' reading too. A person reads the report to set direction, so a figure that
  reads 0 where it is unknown misleads them.
- **Contracts:**
  - *Trackers*: core never calls `gh`, and a tracker never reads `.sdlc/`.
  - Retro is read-only but for its report, and an item no record could show is `unmeasured`,
    never `unused`.
  - `metrics.py` is pure.
  - The register is read through `register_of()` alone.
  - `REGISTER_CACHE`, if the history reading is cached.

## Constraints

- A file register's retrospective is unchanged, figure for figure, and makes no network call.
- Nothing is written to GitHub: the reading is read-only.
- Retro's window is the same one for both readings. The move's date comes from history, not a
  setting the person keeps.

## Open questions

- ~~Where does the switch show?~~ Resolved: the first first-parent commit in the window whose config (`_config_at()`) says `[register] backend = "issues"`; only the config decides, so 589's move needs nothing more (spec R1).
- ~~How much of GitHub does one retrospective read, and is it cached?~~ Resolved: comments updated since the window's start in one paginated read, every issue only when a milestone needs it, the closed dropped issues only where `land` is `"pr"`; no cache between runs (spec R3, R12, R14, R19).
- ~~Does a teammate's filing count as the team's?~~ Resolved: the team's, with no login in the JSON or the committed report (spec R19).
- ~~Does `_close_apart()`'s archive put the reason and stage on the issue in a readable shape?~~ Resolved: the reason is there, the stage and proposals aren't, so a `<!-- sdlc:dropped reached=… proposed=… -->` line is added; older drops read `unknown` (spec R13).
