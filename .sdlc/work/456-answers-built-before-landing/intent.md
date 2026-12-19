---
id: 456
slug: answers-built-before-landing
tier: 2
impact: minor
stage: shipped
created: 2026-12-19
opened: 2026-12-19T01:59Z
updated: 2026-12-19
shipped: 2026-12-19
idea: [2026-12-19-8, 2026-12-19-13]
depends_on:
serves: [O6]
origin: self
---

# 456 — Answers are built before landing, and the landing never edits code

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A factory change at `stage: test` can carry an answer of the person's that the build doesn't
follow, and nothing before the landing either says so or can build it.

**Ready shows changes that can't land as they stand (2026-12-19-8).** `sdlc.answered()` counts an
ESCALATE as answered once `needs_of()` names nothing (every ledger line ticked, every gate reason
cleared, any Reconsider look acknowledged), and never asks whether an answer is one the build
made. `factory.py ask --answered` does, and says `next: rebuild` when an answer isn't
`KEPT_ANSWER`, or when a reviewer's or the approver's default was kept with no later builder round
saying `- BUILT:` for it (`unbuilt_defaults()`). But `column()` doesn't read that, so the card sits
in Ready under "escalated: answered". A READY is worse off: if the person answers one of its
carried defaults differently at decide, `column()` still says Ready, and `land_signals()` in
`plugins/factory/scripts/landing.py` reads no unbuilt answers. The line is ticked, so neither
`open` nor `assumed` fires, and with no other signal the batch reads clear and its WAIT approves
itself. One record is missing too: `ask` knows which ids were just answered only because decide
passes them, and the ledger records no round for an answer.

**There is no light way to build an answer, so the landing edits code (2026-12-19-13).**
`decided_after_decision()` refuses to resume the builder once `decision.md` exists, and `tell`
refuses at `stage: test`, so `rebuild` means a whole new run through `restart` for an ESCALATE, or
`/sdlc:ship` by hand for a READY. The light way that does exist is inside the landing: a `yes,
with a change` sends the person's words to the builder in the train (`land-fix --ask`, `agent
--task land-fix`, `land-fix --commit`, `cmd_land_fix()`), gated at the tip and reviewed in a
`land-<n>` round (`land_verdict()`). A landing review that keeps a change ejects it, and its next
landing offers the kept lines as the fix (`kept_at_landing()`, one try by `_fix_tried()`); a
put-back carries the fix in `runs/land-fix-carried` (`LAND_FIX_CARRIED`, `carried_fix()`). So code
is written after the approver decided, inside a step whose question is about landing.

## Outcome

- A change at `stage: test` with an answer its build doesn't follow (an answer departing from the
  default, or a kept reviewer's or approver's default, with no builder round past its raised round
  saying `- BUILT: D<n>`) is under Needs you on the board and in `status`, ESCALATE or READY alike:
  `factory_records.reading()` gives an `unbuilt` list by a pinned copy of `ask`'s rule, `needs_of()`
  names it, `answered()` turns false, and the card's row reads "Answers not built · build it
  first", its hover naming the lines.
- `land_signals()` gives an `unbuilt` signal, a new kind in `SIGNAL_KINDS` that autopilot's risk
  budget weighs, so a landing with one never approves itself.
- The builder writes `- BUILT: D<n>` for every answer a round builds, not only for other roles'
  defaults, and the spec says how a run from before that rule reads.
- Another build round can run at `stage: test`, started only from the person's words (an answer
  the build doesn't follow, a landing review's kept change, or a direction): the builder, then the
  gate on `[commands] round_check`, then a review only for a diff touching `[review] sensitive` or
  past a size the base branch sets. The approver's decision stands, with no new approve step. Its
  record says which answers it built, so `ask --answered` and the board see them built. It is never
  autopilot's.
- The landing never edits code. The fix half of `yes, with a change` (another impact stays),
  `land-fix`, the carried fix, the `kept` offer, `fix` in `LAND_STEPS`, the board's `LAND_AT` and
  `LAND_LABEL['fix']`, `land-fix` in `LAND_TASK_STEP`, and the `fixed` and `kept` kinds in
  `SIGNAL_KINDS` retire. A change whose landing review keeps something is ejected back to another
  build round; a landing round's full review runs only for a conflict resolution
  (`runs/land-resolved`), and a clean rebase keeps its behaviour check.
- `/sdlc-factory:decide`'s `rebuild` and the board name the new round as the way on, for a READY as
  for an ESCALATE.

## Adds or removes

It adds one build round at `stage: test`, one `unbuilt` reading and signal, and one record line the
builder writes. It removes more: the landing's fix path whole (its command, agent task, step,
carried state, `kept` offer and two signal kinds) and the READY-by-hand detour for an unbuilt
answer. Removing the landing fix alone wouldn't do: without a round at `stage: test` an unbuilt
answer on a READY could only be shipped by hand, and without the `unbuilt` reading the board would
keep showing it in Ready.

## Affected

- **Area:** the factory's build loop and landing, core's reading of a factory run, the board.
- **Files & components:** `plugins/factory/scripts/factory.py` (`ask`, `unbuilt_defaults()`,
  `BUILT_RE`, `decided_after_decision()`, `tell`, `verdicts`, `LAND_TASK_STEP`, the builder's task
  prompts), `plugins/factory/scripts/landing.py` (`cmd_land_fix()`, `land_signals()`,
  `SIGNAL_KINDS`, `kept_at_landing()`, `_fix_tried()`, `carried_fix()`, `LAND_STEPS`, the train
  loop), `plugins/factory/agents/builder.md`, the factory's `build`, `land` and `decide` skills,
  `scripts/factory_records.py`, `scripts/sdlc.py` (`needs_of()`, `answered()`, `column()`),
  `scripts/board.py` and `scripts/board.html`, `plugins/factory/README.md`, `docs/REFERENCE.md`,
  and their tests.
- **Downstream:** the person at every landing question and decide; autopilot's risk budget; the
  board and `status`; any change already at `stage: test` with a carried fix or a kept offer when
  this lands.
- **Contracts:** `land`'s WAIT and what its yes approves (Always Tier 2: a skill's WAIT step);
  `factory_records.py`'s copies pinned by `tests/test_modules.py`; no agent edits an approved spec;
  `--by autopilot` never names a person's fix; only the builder and the resolver edit code; no
  agent commits.

## Constraints

- The new round starts only from the person's words, never an agent's or autopilot's.
- A change already carrying `runs/land-fix-carried` or a `kept` offer when this lands isn't
  stranded: the spec says how its next landing or build reads.
- A run from before the `- BUILT: D<n>` rule never reads as all-unbuilt by accident.
- The decision recorded in `decision.md` is never rewritten by the new round.

## Open questions

- ~~What size of diff calls for a review in the new round, and is it a base branch key with a
  default, or fixed?~~ Resolved: a base branch key, `.sdlc/factory.toml` `[patch] review_lines`,
  default 200, 0 meaning always, besides any `[review] sensitive` path (spec R13).
- ~~Is the new round a task of `/sdlc-factory:build NNN` at `stage: test`, or a skill of its own?~~
  Resolved: a mode of `/sdlc-factory:build NNN`, the patch round (spec R9, R24).
- ~~How does a run from before the `- BUILT: D<n>` rule read: its changed answers counted unbuilt,
  or trusted as built?~~ Resolved: answers a builder was sent during the build read built by their
  vouched directed record; answers given at decide after the decision read unbuilt (spec R2).
- ~~Does the round's own gate replace the train's tip gate for that change, or stand beside it?~~
  Resolved: it stands beside it; the train still gates the tip with `[commands] check` (spec R12).
