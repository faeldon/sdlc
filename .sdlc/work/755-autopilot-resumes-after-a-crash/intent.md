---
id: 755
slug: autopilot-resumes-after-a-crash
tier: 2
impact: minor
stage: shipped
created: 2026-12-31
opened: 2026-12-31T02:12Z
updated: 2026-12-31
shipped: 2026-12-31
idea: 2026-12-31-5
depends_on:
serves: [O6]
origin: self
---

# 755 — An interrupted autopilot run picks itself back up

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

An autopilot run is for the hours nobody is at the keyboard. When its loop's process ends early (the
session that started it closed, the machine restarted), the run waits for the person to type
`autopilot --run` again, while its approved hours keep counting from `started`. A run interrupted
soon after the person leaves can be out of time before they are back.

Running that command on a timer would do it, but it isn't safe to do often yet. `run_loop()` checks
only that no other loop holds the run lock. It never asks whether a step the dead loop started is
still working. A change's busy lock marks that a step is running and stops no second one
(`_busy()`), so a resume soon after a crash can start a second builder in a worktree where the first
is still editing. A person restarting by hand hours later rarely meets this; a timer could.

`autopilot --run` also exits 1 when there is nothing to do (a loop already running, a run that
ended, no run at all), so a timer calling it would report a failure on most of its ticks.

## Outcome

- One command, `factory.py autopilot --resume`, is safe to call at any time and as often as wanted.
  It carries on an interrupted run, and otherwise changes nothing, says why in a line and exits 0:
  no run, a run that ended, a loop already running, or a step of the interrupted run still working.
- No resume, by the timer or by the person's own `--run`, starts a step on a change where a step the
  dead loop started is still working.
- A resumed run keeps the goal, cap, hours, budgets and guards the person approved. `--resume` never
  begins a run and never reopens one that ended or was cancelled.
- The resumed loop outlives the session or scheduled task that called `--resume`.
- Once a run begins, `/sdlc-factory:autopilot` tells the person how to have it resume by itself: a
  local scheduled task in Claude Desktop, with the prompt to paste, how often, and what it needs.
- **Moves O6:** an approved run finishes its hours after an interruption without the person.

## Adds or removes

It adds one flag, one check before a loop starts, and a few lines the skill prints. The timer is
Claude Code's own, so the plugin adds no scheduler and writes nothing outside the repo. Removing
something wouldn't do: nothing today restarts a loop whose process is gone. The check is a guard, not
advice, since a second builder in one worktree can lose work.

## Affected

- **Area:** the factory's autopilot
- **Files & components:** `plugins/factory/scripts/autopilot.py`, `factory.py` (the flag),
  `plugins/factory/skills/autopilot/SKILL.md`, `plugins/factory/README.md`, `docs/FEATURES.md` if its
  entry needs it, `tests/test_autopilot.py`
- **Downstream:** hosts with `[autopilot] enabled = true`; nothing changes for one that sets no timer
  but the check before `--run`
- **Contracts:** autopilot's one WAIT approves one bounded run; its run lock; the busy lock; the
  scripts run on Windows

## Constraints

- The skill's WAIT, its question and what it approves stay as they are.
- `--resume` goes in no skill's `allowed-tools` and no allow rule the plugin proposes: letting the
  scheduled task run it unasked is the person's setting to make.
- Nothing the plugin does creates, edits or removes a scheduled task.
- `--cancel` stops a resumed run as it stops any other, and no later tick starts it again.
- No new config key, and no change to what the state file already holds means.

## Open questions

- ~~After a crash between two commands of one step (a Tier 2's `spec` step is four), does the next
  loop carry on, or hold the change on a refusal?~~ Resolved: as today. Before `write-spec` it runs
  the step again; after it, `write-spec` refuses and the change is held for the person.
- ~~Where does a resumed loop's output go, so the person can read why it ended?~~ Resolved: to
  `loop.log` in the run's folder, one stamped line a resume (R6).
- ~~Should a loop that keeps dying be resumed without limit? The cap and the hours bound it
  already.~~ Resolved: yes, with no limit of its own.
