---
id: 681
slug: early-stages-start-from-the-remote-base
tier: 2
impact: patch
stage: shipped
created: 2026-12-30
opened: 2026-12-30T00:00Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-4
depends_on:
serves: [O2]
origin: self
---

# 681 — Opening a change and ship's base start from the remote's base

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A change starts from the local base branch and is brought up to date with the local base branch,
and nothing before the landing asks the remote where the base is.

- `sdlc.py new` branches from the local base, and `sdlc.py base` and `sdlc.py resolve` bring a
  change up to date with it (`behind_trunk(main, branch, trunk)` in `cmd_base()`), all from local
  refs. The factory's `fresh`, `open-seed` and a train's bring-up call those commands, and
  `factory.py` runs no network git call of its own.
- So a clone that hasn't fetched builds, gates and reviews a change on a stale base, and learns of
  it only at the landing: a pull-request close rebases it there, a local close's push is refused,
  and a train under `land = "pr"` refuses to begin until someone pulls by hand.

The person's requirement, from the design discussion of 2026-12-30: as teammates' changes merge on
the remote, each of their own parallel changes should pick that up at every stage that starts
from the base, "just basically a git pull", so that they don't "do a lot of change locally and
then only get blocked at the landing stage because my current version is not in sync with the
remote repository".

## Outcome

- `sdlc.py new`, `sdlc.py base` and `sdlc.py resolve` (its start) first sync the local base with
  the configured remote's: fetch the base branch, and fast-forward the local one when it is
  strictly behind, the main checkout is on the base and it is clean. Never forced, never a merge
  or a rebase of the base, and under the main lock like every write to it.
- Every other case leaves the base where it is and says why in the command's JSON, as a note,
  never a refusal: no remote, a remote that couldn't be read, a main checkout on another branch
  or with uncommitted tracked changes, a local base that is ahead or has diverged, and `new
  --base` naming another branch. Offline, an early stage carries on with that note.
- A repo with no remote behaves exactly as today, with no note and no added output:
  `tests/test_adoption.py`'s bare run from `new` to `close` is unchanged.
- It applies under both `land` values, wherever the remote holds the base branch.
- The factory gets it through those commands: `fresh`, `open-seed` and a train's bring-up report
  the note where there is one, and `factory.py` still runs no network git call.
- In the plugin's own repo, a sync that would bring new `scripts/` under the running process
  leaves the base unmoved and prints the hand command.
- AGENTS.md's *Writes before a WAIT* and `cmd_base()`'s docstring say what now moves before a
  yes: the local base branch, only forward, only to what the remote already holds.

- **Moves O2:** a change is built and gated on the base as the remote has it, so work isn't
  redone, or a landing refused, because the clone was stale.

## Adds or removes

It adds one step, a fetch and a guarded fast-forward, inside three existing commands, and one
kind of write made before a WAIT. Removing something wouldn't do: the staleness comes from a read
nobody makes. It adds no config key and no new command: the train's own sync, which needs a
command, is a seed of its own (2026-12-30-7).

## Affected

- **Area:** how a change starts and is brought up to date: `scripts/sdlc.py`, with the remote
  reads in `scripts/closing.py`.
- **Files & components:** `closing._read_base()` and `_move_base()` (reused or lifted so a caller
  without a `_Close` can use them), `cmd_new`, `cmd_base`, `cmd_resolve`; `factory.py`'s `fresh`
  and `open-seed` reports; `skills/ship` and `skills/intent` where they read `base`'s and `new`'s
  output; AGENTS.md, `docs/REFERENCE.md`; `tests/test_sdlc.py`, `tests/test_resolve.py`,
  `tests/test_factory_gate.py`, `tests/test_modules.py` (what `sdlc.py` asks of `closing.py`),
  `tests/test_adoption.py`.
- **Downstream:** every host with a remote. Their main checkout's base branch now moves forward
  at `new` and `base` when the remote is ahead, which also changes the config later steps read
  from the base (`_config_at()`): intended, and to be said in REFERENCE.md.
- **Contracts:** *Writes before a WAIT* (ten today); *The base branch* (never `main` in a git
  call, `trunk_refusal()`); *Updates* (the writes made with no WAIT); never a stash, never a
  merge of the base into a branch; the Windows rules for every `subprocess.run`.

## Constraints

- An early stage never refuses because of the remote: only a landing does, and that is another
  seed (2026-12-30-5).
- Never forced, and the local base never moves when it holds commits the remote lacks.
- Autopilot runs `new` unattended, and its run ends when its own code changes under it
  (`code_changed()`): the plugin's-own-repo guard above must hold there too.
- A held change and a train member are not brought up to date today (`cmd_fresh` returns before
  `sdlc.py base`); that stays.
- A fast-forward at an early stage is not a landing here: it must not open or run another
  change's deploy.

## Open questions

- ~~Which remote: `[release] remote`, as close's pull-request path uses, or the base branch's own
  upstream?~~ Resolved: `[release] remote`, the one close, `checkout` and the status nudge read.
- ~~How long may the fetch take before it gives up with a note, so an unreachable remote doesn't
  stall every `new` and `base`?~~ Resolved: 30 seconds, `PULL_BASE_TIMEOUT` (spec R9).
- ~~Should `status` say when the local base is behind the remote as last fetched, or is the note
  at `new` and `base` enough?~~ Resolved: not in this change; the note is enough for now.
- ~~Do the read-only readings that run a host's command from the base tip (`preflight`'s cases,
  `land-check`'s probe) accept a stale base between ships, or say so?~~ Resolved: left as they
  are; the tip is as fresh as the last `new` or `base`.
