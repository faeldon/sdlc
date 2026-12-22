---
id: 524
slug: status-gives-the-orientation
tier: 2
impact: minor
stage: shipped
created: 2026-12-22
opened: 2026-12-22T06:00Z
updated: 2026-12-22
shipped: 2026-12-22
idea: 2026-12-22-12
depends_on: [523]
serves: [O6, O5]
origin: self
---

# 524 — /sdlc:status gives the orientation report, with more when the factory is enabled

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

There are two answers to "where do things stand, and what's next for me?", and the more useful one
has no command. `/sdlc:status` (`skills/status/SKILL.md`) ends its report with a shape line, any
problems, one recommended next step and at most two runners-up. The factory's supervisor gives a
fuller update from `plugins/factory/prompts/orienting.md`: the person's ranked instructions first,
then **Where things stand** in status groups (in progress, blocked) and **Next for you** as
numbered steps, each with its command, so every step waiting on the person is in front of them and
they can say "do 2". But that update exists only in a supervisor session, which the person gets by
asking in their own words ("orient"); asked for the official command, there was none to give.

The person's words: they want to "just invoke the status skill", whether the factory is enabled or
not, and get more information when it is: "one command to remember, since status is such a common
command", rather than a new one for orientation.

Two lines constrain how. `/sdlc:status` is a core skill every host uses, with or without the
factory, and an sdlc skill never runs `factory.py` (`test_sdlc_loads_nothing_from_plugins`, and
AGENTS.md's *The factory*). And the orientation reads `factory.py sweep`, `train` and
`instruct --list` beside `sdlc.py status`, though `status` already prints most of what they hold:
`■ Stalled`, `■ Needs you`, a train under way and a landing in flight, any deploy owed, and the
person's instructions, ranked (`instruction_line()` in `scripts/sdlc.py`). What it may lack is
sweep's steps whose process is gone without a record, and each instruction's how-to-check words.

## Outcome

- `/sdlc:status`'s report has the orientation's layout, with or without the factory: the person's
  ranked instructions first (when there are any), then **Where things stand** in status groups and
  **Next for you** as numbered steps, each leading with its exact command, in the order of picks
  its Step 3 already sets. Without the factory the groups are the board's columns and the
  register's next up; the report still comes from one `sdlc.py status` call and reads no doc.
- With `config`'s `factory.enabled` true, the skill reads a side file of its own that holds the
  orientation's judgment (when to land now or wait, how to weigh overlaps, checking each
  instruction against its own how-to-check words), and its report says what that judgment finds.
  Without the factory the side file is never read.
- Whatever the orientation reads from `factory.py` that `sdlc.py status` doesn't show, `status`
  shows, read through `run_records.py` or a copy of the factory's parsing pinned by a test, never
  by running `factory.py`; the factory README's *What sdlc reads and writes of the factory's*
  names each file it reads.
- `prompts/orienting.md` keeps its `SessionStart` hook, and its update section names
  `/sdlc:status`'s report as the layout, so the plugin has one.
- `./check.sh` passes.
- **Moves O6:** the person sees every step a factory run needs from them with the command they
  already use, not only in a supervisor session.
- **Moves O5:** a host without the factory reads no more than the status skill and its one
  `sdlc.py status` call.

## Adds or removes

Adds a side file to the status skill and whatever fields `sdlc.py status` lacks, and rewrites the
skill's report step. It removes the second layout: the orientation's update section points at
status's report instead of describing its own. Moving the judgment into `sdlc.py` instead would put
weighing (land now or wait) into code, which the plugin keeps in skills.

## Affected

- **Area:** the core's status skill and `sdlc.py status`; the factory's orientation prompt.
- **Files & components:** `skills/status/SKILL.md` and a new side file beside it;
  `scripts/sdlc.py` (`cmd_status()` and what it reads); `plugins/factory/prompts/orienting.md`;
  the factory README's list of what sdlc reads; `tests/test_skills.py`, tests on `status`, and any
  pinned copies of factory parsing.
- **Downstream:** every person who runs `/sdlc:status`, in every host; the supervisor session,
  which follows `orienting.md` after each summary; `status --json`'s readers, if fields are added.
- **Contracts:** sdlc never runs `factory.py`, and each reads the other's files through copies
  pinned by tests; skill side files (named by `SKILL.md`, no WAIT); `READS_CONFIG` for a skill that
  reads `factory.enabled`.

## Constraints

- The status skill stays read-only, one `sdlc.py status` call (plus `vet --strict`), and reads no
  process doc or change artifact but in its Step 4.
- No factory-only command, file or word appears in the report of a host without the factory.
- The order of picks in the skill's Step 3 stays the rule the numbered steps follow.

## Open questions

- ~~Which of sweep's, train's and `instruct --list`'s facts does `sdlc.py status` lack today, and
  can each be read without the factory's own logic (`loop_state()`, which sweep uses)?~~ Resolved:
  two, a run at `build` with no owed record and nothing running (R3, R4), and a train's order and
  step (R5 to R7); both read without `loop_state()`. How-to-check words are already printed.
- ~~Does the side file take the orientation's whole *Reading and judging* part, or only what the
  status report needs, leaving the rest in `orienting.md` for the supervisor?~~ Resolved: only what
  the report needs (landing, overlaps, instruction checks, the groups); the rest stays in
  `orienting.md`, which the hook prints whole (R15, R17).
- ~~Does the orientation's **Focus priorities** part (progress per ranked instruction) come into
  status too, or stay the supervisor's?~~ Resolved: it comes in, the ranked lines always and their
  progress only with the factory (R9, R15).
- ~~Does editing the status skill put paid skill cases in scope at the landing, and if so, which?~~
  Resolved: no, no case in `evals/` covers `status`.
