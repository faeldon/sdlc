---
id: 624
slug: agent-sessions-weighed
tier: 1
impact: none
stage: shipped
created: 2026-12-27
opened: 2026-12-27T03:31Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-24-5
depends_on:
serves: [O7]
origin: self
---

# 624 — factory.py agent is weighed against Claude Code's background sessions

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`factory.py agent` starts every agent as a headless session of its own
(`claude -p <prompt> --agent sdlc-factory:<role> --model … --permission-mode … --output-format
stream-json --verbose --session-id|--resume <id>`, `plugins/factory/scripts/factory.py`), files
its reply in the change's folder, keeps its session id for the role's next round, and records
its cost from the stream. Around that call sit the factory's guards: the records ledger that
vouches for a reply (`vouched()`), the stop when the change's `HEAD` moves, the machine's slots
(`machine_pool.py`), the busy lock `sweep` reads, the person's writes watched across an editing
session, the audit of the session's commands, and the child environment every session gets
(`child_env()`).

Claude Code 2.1.352 now offers part of this itself. The snapshot taken today
(`.sdlc/reports/harness-2026-12-27.json`) shows background sessions (`--bg`/`--background`,
`--name`, `claude agents`, `attach`, `logs`, `stop`, `respawn`, `rm`) and, inside a session,
`SendMessage`, `ListAgents`, `TaskStop` and `Monitor`. M36 asks that `factory.py agent` be weighed
against them. The process doc says an overlap is never swapped in unweighed: it is evaluated for
cost, behaviour and availability, and ends adopt, wrap or keep, with the feature's overlap marker
set to match. No evaluation has been done, and `docs/FEATURES.md` carries no marker for these
built-ins, so the retrospective can't tell whether they were weighed.

- **Moves O7:** the factory keeps only the session plumbing a built-in doesn't already give, and
  says why for each part it keeps.

## Outcome

- An evaluation in the change's folder (`evaluation.md`) takes each part of what `factory.py
  agent` does, and each guard around it, and says for each whether a background-session built-in
  covers it, partly covers it, or doesn't. For each it gives the evidence: the built-in's own help
  or docs as read on this install, and the factory code that does it today (by function).
- It weighs the three things the process doc names:
  - **cost**, from the figures already recorded for agent runs;
  - **behaviour**: whether a background session keeps what the factory relies on, namely the
    reply filed where `verdicts` reads it, the evidence, verdict and decision lines, the
    worktree, the session resumed per role, the cost read from the stream, and the exit the
    supervisor wakes on;
  - **availability**: by plan, provider and the minimum version.
- It ends with one verdict, **keep** or **wrap**, never adopt: this change swaps nothing.
- `docs/FEATURES.md`'s `factory` entry carries an overlap marker for each built-in weighed
  (`cli:agents`, `flag:--bg`, `tool:SendMessage`, and any other the evaluation finds overlapping),
  each in the verdict's state. `sdlc.py retro`'s harness reading and the feature-map test accept
  them.
- `plugins/factory/README.md`, where it describes `factory.py agent`, says in a few lines which
  built-ins were weighed and why the factory keeps its own call, pointing to the change by number.
- Each part a built-in could take over later is proposed as a seed, an unticked line in the
  change's `notes.md`, for the landing to file. Nothing is changed in the code.
- `./check.sh` passes.

## Adds or removes

It adds an evaluation and markers, and removes nothing. Removing anything is what the evaluation
decides about, and any removal is a later change of its own.

## Affected

- **Area:** the factory's agent sessions; the feature map.
- **Files & components:** `docs/FEATURES.md` (the `factory` entry), `plugins/factory/README.md`,
  and the change's own `evaluation.md` and `notes.md`.
- **Downstream:** `sdlc.py retro`'s harness reading, which stops proposing an evaluate seed for
  the overlaps marked.
- **Contracts:** none. The overlap marker's grammar is used as it stands.

## Constraints

- No code change, and no session started with a background flag: it is an evaluation, never a
  swap.
- Only what this install shows is claimed as present. Anything the help and docs leave unclear
  is said as unknown, never guessed.
- A comparison that would need paid runs on both sides is not run by an agent. It is named in the
  evaluation as the person's to run, with the command and what it would settle.

## Open questions

## Approach

1. Read the snapshot, then `claude --help`, `claude agents --help` and each background
   subcommand's `--help`, all free and starting no session. Then read the factory's agent path:
   `cmd_agent()` and `_claude()` in `factory.py`, `vouched()`, the HEAD check, `machine_pool.py`,
   the busy lock, `child_env()`, `watched_texts()` and the command audit.
2. Write `evaluation.md` as a table, one row per part:
   - the part;
   - how the factory does it, by function;
   - the built-in that might do it, if any;
   - covers, partly or no, with the evidence;
   - what moving it would lose.

   Then the cost, behaviour and availability paragraphs, and the verdict with its reason. Take
   the cost from the agent runs' recorded figures. A background session's own cost is unmeasured
   unless its docs say otherwise.
3. Add the overlap markers to `docs/FEATURES.md`'s `factory` entry, after the existing
   `tool:Workflow`, in the verdict's state.
4. Add the short README paragraph.
5. Put any part worth taking over later in `notes.md` as an unticked line with its proposed seed.
6. Run `./check.sh`.
