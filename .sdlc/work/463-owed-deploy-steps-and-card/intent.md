---
id: 463
slug: owed-deploy-steps-and-card
tier: 2
impact: minor
stage: shipped
created: 2026-12-19
opened: 2026-12-19T09:17Z
updated: 2026-12-19
shipped: 2026-12-19
idea: 2026-12-19-20
depends_on:
serves: [O3]
origin: host
---

# 463 — An owed deploy lists the person's steps, and its card opens on them

## Problem

When a landed change's deploy leaves work for the person, the board and `status` give them one
sentence and no way in (idea 2026-12-19-20, found using the plugin in another repo).

`closing.py`'s `deploy_outcome()` reads a deploy as `owed` only when its last stdout line is
`SDLC-OWED: <command>`, and keeps one `command`. A host whose deploy hands the person several
steps has no way to say so: in the host where this was found, the deploy stopped with exit 77,
meaning "the rest is yours", and its way on was four steps in order (an attended setup and the
statement it prints, an admin deploy that hands back one script to run by hand and mark done,
`sdlc.py deployed <NNN>`, then `/sdlc-factory:land` to end the train stopped on it). With no
marker line it was recorded `failed`, with the last stderr line its task runner printed
(`[deploy] ERROR task failed`), and the board said `deploy failed` in red.

The record keeps only that one line, cut to `DEPLOY_LINE` (300 characters), so nothing else can be
shown. The board's `deployCard()` in `scripts/board.html` is a plain card with `deploy_line()`'s
sentence, which its own comment says has "nothing to open": no click, no drawer, no command to
copy, and no word that a landing train is stopped on it (`landing.py`'s `_deploy_stop()`). The
person learns the steps only from the session that ran the landing, and loses them when that
session's context goes.

## Outcome

- A deploy's output may name several owed steps: every `SDLC-OWED: <command>` line at the end of
  its stdout, in order, is one step, and the record keeps them as a list. One marker line reads
  exactly as today, and a record written before this change (one `command`) still reads.
- The record keeps the deploy's command, its exit and the tail of its output (a bounded number of
  lines) beside its state, so what ran can be shown after the session that ran it is gone.
- The board's deploy card says its state in plain words (`your steps` for owed, `failed` for a
  fault), and opens a drawer like a change's: each owed step as a command to copy, in order, the
  deploy command that ran with its exit and the output's tail, and the way on, `sdlc.py deployed
  <NNN>`, then `/sdlc-factory:land` when a landing train is stopped on it.
- A failed deploy's card says how a host marks a step as the person's (`SDLC-OWED:` lines), so a
  host whose exit means "your turn" can stop reading as a fault.
- `status` and the landing's stop list the same steps, in the same order.
- `docs/REFERENCE.md`'s deploy section states the several-steps form and what the record keeps.
- Tests prove each: several marker lines read as steps in order; one reads as today; an old record
  reads; the tail is kept and bounded; the card opens a drawer with the steps and the way on.

## Adds or removes

Adds a list of steps and an output tail to the deploy record, and a drawer for the deploy card.
Nothing underneath can be removed instead: the one-command `owed` stays a valid form of the list,
and the card's sentence stays as the drawer's summary.

## Open questions

- ~~How many lines of the deploy's output does the record keep, and are they stdout, stderr or both?~~ Resolved: the last 20 non-empty lines of each stream, kept apart, each cut to 300 characters (spec R4).
- ~~Should a host be able to name an exit code that means "owed" (as 77 meant in the host this was
  found in), or do the `SDLC-OWED:` lines stay the only way to say it?~~ Resolved: the `SDLC-OWED:` lines stay the only way, and a failed card names them (spec R12, Alternatives rejected).
- ~~Does the drawer show the owed steps' commands for copying only, or also a way to tick a step
  done before `sdlc.py deployed` clears the whole deploy?~~ Resolved: copying only, since the board writes nothing (spec R13).
