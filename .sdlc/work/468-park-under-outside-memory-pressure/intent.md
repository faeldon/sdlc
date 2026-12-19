---
id: 468
slug: park-under-outside-memory-pressure
tier: 2
impact: patch
stage: shipped
created: 2026-12-19
opened: 2026-12-19T12:08Z
updated: 2026-12-19
shipped: 2026-12-19
idea: 2026-12-19-27
depends_on:
serves: [O3, O6]
origin: self
fixes: [2026-12-19-27]
---

# 468 — Under memory pressure the factory didn't cause, it parks the change and names the cause instead of starting sessions that time out

## Problem

**When the kernel reports memory pressure from something outside the factory, the factory still
starts agent sessions, and each one spends its round waiting and replies having checked nothing
(2026-12-19-27).** Every agent's Bash command runs through `command-run` (`plugins/factory/
scripts/factory.py`, around `COMMAND_BUSY_EXIT`), which holds the agent's weight of the machine's
pool and, while `_short_of_memory()` reads pressure, waits up to `COMMAND_WAIT` (300 seconds),
then gives up with one line and exit 75. A reviewer whose commands all exit 75 replies UNRUN
(`unrun_reply()`), which is a mend stop, so the run spends its one mend for that role redoing it.
A gate that waits out the memory already parks the change on `MEMORY_BUSY` (`parking.py`), but
nothing stops an agent session from starting into the same pressure.

That is right when the pressure is the factory's own: its sessions finish and free what they
hold. It is wrong when the pressure comes from outside. On 2026-12-19 `fseventsd` held 8 GB at
140% CPU while each factory session held about 150 MB; the kernel held level 2 for minutes; all
five of 463's round-1 reviewers that ran commands came back UNRUN, and 465's builder lost about
40 of its first 60 minutes. Nothing the factory waited on could free that memory: only the person
restarting `fseventsd` did. Meanwhile `/sdlc:status` and the board's Machine strip showed the
pressure but not its cause, so the stall read as the factory's own (the person asked whether it
was a deadlock).

464 gave the reading its figures (`MACHINE_READING`'s `mem_wanted`, `mem_has`, `mem_parts`,
`mem_critical`, written by `_read_memory()`), which say how much memory is wanted and in what
parts, but not how much of it the factory's own steps hold, so nothing can yet tell the two cases
apart.

Open nit on these paths, for the spec-writer to weigh: 2026-12-19-23 (rename the board's `.flag`
rule to `.reg-problem`, S, board).

## Outcome

- The machine reading also records how much memory the factory's own steps hold (the processes of
  the steps holding slots, as `HOLD_NAME`'s holds name them) and the largest process outside them
  by its name and memory, so a reading under pressure says whether the factory's own share could
  free it.
- Under pressure the factory's own share can't account for, a step that would start an agent
  session parks the change instead, as a host's busy answer parks one (`runs/parked.md`, resource
  `memory`, holder the largest process outside the factory, its retry and the base branch's
  `[park] deadline`), starting no session and spending no mend. The run resumes when the reading
  clears, through the same `park --wait` and `verdicts` the supervisor already follows.
- Pressure the factory's own steps do account for keeps today's behaviour: steps wait for room,
  and finish freeing it.
- A reviewer reply that came back UNRUN because of outside pressure isn't counted against the
  role's one mend.
- `/sdlc:status`'s Machine line and the board's Machine strip name the largest process outside the
  factory while pressure holds (`memory held by fseventsd, 8.1 GB`), so the person sees the cause.
- Process names stay local: they appear in the reading, `status` and the board, and never in a
  commit, trailer, metric, issue or retrospective figure.
- Tests prove each case on every platform's reading, with stand-in readings, never this machine's.

## Adds or removes

Adds the factory's own share and the outside culprit to the machine reading, one more cause of a
park, and a line in `status` and on the board. Nothing underneath does it instead: the gate's
`MEMORY_BUSY` park already covers gates, and this extends the same park to agent sessions rather
than adding a mechanism; removing the per-command wait would lose the case where the pressure is
the factory's own and clears by itself.

## Affected

- **Area:** the factory's machine admission and parking, `status`'s Machine line, the board's
  Machine strip.
- **Files & components:** `plugins/factory/scripts/factory.py` (`_read_memory()`,
  `memory_figures()`, `command-run`, the agent start, `verdicts`' UNRUN mend count),
  `plugins/factory/scripts/parking.py` (a memory park's fields), `scripts/sdlc.py`
  (`machine_use()`, `status`' Machine line), `scripts/factory_records.py` (its copy of the
  reading's parsing), `scripts/board.html` (the strip), their tests and docs.
- **Downstream:** every factory run, autopilot and the landing train (a landing's busy gate stops
  the train rather than parking, which stays as it is); the board and `status`.
- **Contracts:** `[review] sensitive` paths (`factory.py`, `landing.py`'s neighbours); the
  readings' copies pinned between core and the factory (`tests/test_modules.py`); a park is
  vouched by the records ledger before it is written and capped by the base branch's deadline;
  the scripts run on Windows; nothing about a host or this machine is committed.

## Constraints

- Never stop a step for pressure the factory itself causes and will free.
- A park's deadline is the base branch's, never the change's; past it the change stops as any
  park does.
- No new paid run, and no agent is started to diagnose the machine.
- The reading stays a record: no ratio of it admits or holds a step beyond the rule this change
  states.

## Open questions

- ~~What share of the wanted memory counts as "the factory's own could free it": a fixed fraction,
  or whether freeing all of the factory's holds would bring the reading below the pressure line?~~
  Resolved: the spec's R5, the counterfactual (freeing all the factory holds still leaves wanted
  over has) plus one outside process holding more than the whole factory.
- ~~Does a session already running when outside pressure starts park at its next command, or finish
  its round as today?~~ Resolved: it finishes its round (spec R11–R13); its UNRUN reply gets one
  fresh rerun instead of spending its mend.
- ~~How is "largest process outside the factory" read on each platform (`ps` on macOS and Linux,
  the process list on Windows), and what is shown where none reads?~~ Resolved: `ps` on macOS and
  Linux (spec R1–R4); Windows and any unread list keep today's behaviour and name nothing.
- ~~Should the nudge name `fseventsd` specifically with the remedy (a restart, or the scratch volume
  2026-12-19-25 sets up), or only the process and its size?~~ Resolved: only the process and its
  size (spec, Contracts touched: mechanism vs policy).
