---
id: 627
slug: sweep-sees-live-sessions
tier: 1
impact: minor
stage: shipped
created: 2026-12-27
opened: 2026-12-27T05:35Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-27-12
depends_on: [614]
serves: [O3]
origin: self
---

# 627 — Sweep sees whether a change's agent session is still alive

## Problem

`factory.py sweep` decides whether a change is stalled from one witness: the busy lock
`factory.py agent` holds while a step runs (`busy_live()`). A lock the OS freed, or one held by a
process that is no longer the agent's (a wrapper left behind, a session that hung after its work),
reads the same as a step still working, and the supervisor learns which only when the three-hour
`AGENT_TIMEOUT` ends it or the person looks. 624 found that `claude agents --json` lists every live
session on the machine with its `sessionId`, `cwd` and `status` (`busy` or `idle`). A read on
2026-12-27, with two factory builders running on claude 2.1.352, showed the factory's own
`claude -p` sessions are among them, listed as `kind: interactive` with `cwd` at the change's
worktree and `status: busy`, each `sessionId` the last line of that change's
`runs/builder.sessions`. Sweep never reads it, so that second witness goes unused.

## Outcome

- `factory.py sweep` gives each change a `session` field: the role, `sessionId` and `status` of the
  live session `claude agents --json` lists whose `sessionId` is the newest id in one of the
  change's `runs/<agent>.sessions`, or `none` when no such session is listed.
- When `claude agents --json` can't be run or read (no `claude`, a version without `agents`, output
  that isn't a JSON array), `session` is null with a `why`, and sweep's other fields, `stalled`
  included, are exactly as today.
- A change whose busy lock and listed session disagree (a lock held with no session listed, or a
  session `busy` with no lock) says so in a `disagree` line, which `/sdlc-factory:build`'s supervisor
  reports to the person. `stalled` keeps its rule: the session is a second witness, shown, never a
  vote.
- Sweep stays read-only: it starts, stops and writes nothing, and runs `claude agents --json` at most
  once a call, never once a change.

## Adds or removes

It adds one read to sweep and one field a change. A built-in does half of it already
(`claude agents --json` lists the sessions); what it can't say is which change and step a session
belongs to, which only the factory's `runs/<agent>.sessions` holds, so the join has to be the
factory's. The board is left out: it is a server reading on every refresh, and a subprocess per
refresh costs more than sweep's one call, which the supervisor runs only when it asks.

## Affected

- **Area:** the factory's sweep.
- **Files & components:** `plugins/factory/scripts/factory.py` (`cmd_sweep()`, a new reader beside
  `busy_live()`), `scripts/run_records.py` if the newest-id read of a `.sessions` file belongs with
  the other `.sessions` readers there, `plugins/factory/skills/build/SKILL.md`'s sweep paragraph for
  the `disagree` line, the factory's tests, `plugins/factory/README.md` and `AGENTS.md` where they say
  where `factory.py` runs `claude`.
- **Downstream:** `/sdlc:status` and the board read sweep's records only through `run_records.py`,
  so neither changes unless it chooses to show the field.
- **Contracts:** AGENTS.md's "`factory.py agent` is the one place it runs `claude`" (already
  untrue of `claude --version`): this adds a read-only `claude agents --json` in sweep, and the
  sentence is reworded to name both reads as the only other runs. Every child gets `child_env()`;
  the call names `encoding="utf-8"` and is never `shell=True` (`tests/test_windows.py`).

## Constraints

- Read-only, as sweep is now (435 R8): no session started, stopped or attached, nothing written.
- A session is matched only by its `sessionId` against the change's own `runs/*.sessions` ids,
  never by `cwd` or `name` alone: another person's session in the same worktree is not the agent's.
- `claude agents --json`'s row shape is a built-in's and may change: read `sessionId` and `status`
  only, and treat any other shape as unreadable (null with a `why`), never as `none`.
- One call, with a short timeout, so sweep stays as fast as it is.
- No row's `cwd` or `name` is printed: they can name other repos on the machine.

## Open questions

- Should a `disagree` that lasts past `STALL_MINUTES` mark the change stalled after all, once the
  field has been watched for a while? Left as shown-only here.
- Is `none` enough when the newest id belongs to a role whose step already ended, or should the
  field name only the role `owed_by()` says is running?

## Approach

A reader beside `busy_live()`, `live_sessions()`, runs `claude agents --json` once per sweep through
`child_env()` with a short timeout, and returns a map of `sessionId` to `status`, or None with why it
couldn't read. `cmd_sweep()` calls it once before its loop. For each change it reads the newest id of
each `runs/<agent>.sessions` in the folder (one id a line, as `factory.py agent` writes them) and
sets `session` to the first whose id the map holds, as `{role, session_id, status}`, or `none`; null
with `why` when the reader returned None. `disagree` is set when `live` is true and `session` is
`none`, or `live` is false and `session.status` is `busy`. The build skill's sweep paragraph says to
report a `disagree` to the person, naming the change, and to take no step on it. Tests fake `claude`
on `PATH` with a script printing fixed rows: a listed agent session, none, a non-array, a missing
binary, a row from another worktree with a matching `cwd` but another id (not matched), and the
disagree cases; and a test that sweep makes one `claude` call however many changes it lists.
AGENTS.md's sentence on where `factory.py` runs `claude`, and the README's *Mechanism*, name the read.
