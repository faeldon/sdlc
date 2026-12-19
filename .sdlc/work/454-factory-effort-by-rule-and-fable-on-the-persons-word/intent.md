---
id: 454
slug: factory-effort-by-rule-and-fable-on-the-persons-word
tier: 2
impact: minor
stage: shipped
created: 2026-12-19
opened: 2026-12-18T22:54Z
updated: 2026-12-19
shipped: 2026-12-19
idea: 2026-12-19-2
depends_on:
serves: [O6]
origin: self
---

# 454 — Factory agents' effort by rule, and Fable only on the person's word

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Choose each factory agent's effort by rule, and put a change on Fable only when the person says
so. Today every role's model is fixed (`[models]`, else `FIXED_MODELS` and `SCALED` through
`model_for()` in `plugins/factory/scripts/factory.py`), and `factory.py` never passes `--effort`:
`cmd_agent` starts each session as `claude -p … --agent sdlc-factory:<role> --model <model>
--permission-mode <mode>`, the train's resolver and autopilot's planner and intent-writer the same
way (`AUTOPILOT_MODEL`). So every session runs at its model's default, medium on Opus 5.5 and
Sonnet 5.5, unless the person's own `CLAUDE_CODE_EFFORT_LEVEL` or settings say otherwise, which
the run's question never shows. The roles whose misses cost the most (the spec-writer, whose
mistakes carry into every round; the security reviewer; the builder of a Tier 2 change on
`[review] sensitive` paths) get no more thought than a docs reviewer.

Fable 5.2 is the stronger model for the hardest builds, but it is not free to reach for: on a
subscription it draws on at most half the plan's weekly allowance, faster than Opus, and past
that, or on a plan that doesn't include it, on usage credits; and a headless `claude -p` session
bills those credits without asking. So it should run only on the person's word: when they ask for
it on a build, or say yes to it on a restart after an ESCALATE, which is where a fresh builder
starts anyway and where the escalation can say the builder hit its limits.

A person's ultracode setting reaches every factory session too: the sessions inherit the person's
settings, and nothing stops one from fanning out workflow agents the factory neither sees nor
counts in `runs/costs.jsonl`.

## Outcome

- The base branch's `.sdlc/factory.toml` holds an `[effort]` table, by role and case: the
  spec-writer, the security reviewer, and the builder of a Tier 2 change touching `[review]
  sensitive` at `high`, the rest at the model's default, never `max`. Every session the factory
  starts gets `--effort` from it, set when the session starts and kept for the run: a resumed
  session keeps its effort, since changing it clears its cache.
- Fable runs the spec-writer and builder only on the person's word:
  `/sdlc-factory:build NNN --model fable`, an instruction recorded by a person-only command, or
  `yes, on Fable` on a restart's question. The script recommends that answer when the approver
  wrote `## Reconsider the approach`, the rounds ran out, the run stopped as stuck or untestable,
  or it is a second restart, and offers it without recommending it otherwise. Fable starts only
  with a new session, never by switching a resumed one.
- The run's question and preview name each role's model and effort, and, when Fable is in it,
  that Fable draws on the plan's Fable share or usage credits. `runs/costs.jsonl` records each
  run's model and effort.
- Autopilot never picks Fable.
- Every factory session gets `CLAUDE_CODE_DISABLE_WORKFLOWS=1`, so a person's ultracode setting
  can't fan out agents the factory doesn't see or count.
- **Moves O6:** a factory build puts its depth where misses cost the most, and spends on Fable
  only what the person approved in a question, so autonomy costs no surprise and escapes no more
  often.

## Adds or removes

Adds a config table (`[effort]`), an `--effort` flag on every agent session, a `--model fable`
option and its record, a restart answer, a recommendation rule, an env var in `child_env()`, and
two columns in `costs.jsonl`. Nothing underneath does this instead: `[models]` is per role for
every run and can't say "this change, on the person's word", and the person's own effort settings
reach the sessions without the question naming them.

## Affected

- **Area:** the factory (`plugins/factory/`)
- **Files & components:** `plugins/factory/scripts/factory.py` (`model_for()`, `cmd_agent`, the
  train resolver's and autopilot's session starts, `child_env()`, `record_cost()`, `cmd_start`'s
  question and preview, `restart_state()`/`cmd_restart`), `plugins/factory/scripts/autopilot.py`,
  the build skill (`plugins/factory/skills/build/SKILL.md`), `plugins/factory/README.md`,
  `.sdlc/factory.toml`, `docs/REFERENCE.md` if it names factory keys, and the tests that pin the
  agent's flags (`tests/test_factory_agent.py`) and the run's question.
- **Downstream:** every host that runs the factory: its sessions' cost and depth change, and its
  run question reads differently. The retrospective reads `costs.jsonl`.
- **Contracts:** the WAIT's question and preview are the script's (the preview names every role's
  model); autopilot's single WAIT and the rule that it never upgrades a change or acts on what the
  person didn't say; `child_env()` as the one source of every session's environment; `factory.py
  agent` as the one place the factory runs `claude`; setup's drift for a new factory key.

## Constraints

- No Fable session starts without a question the person answered that named it. Autopilot never
  starts one.
- A resumed session never changes model or effort.
- Never `max` effort by default.
- The person's words for an instruction never go on a command line.

## Open questions

- ~~Does the `--model fable` flag go on `start --for build`, or is it only an instruction recorded
  before the question?~~ Resolved: on `start --for build`, which only shows it; after the yes the
  person-only `factory.py fable <NNN>` records it (spec R8, R11).
- ~~Which effort does each role run at on Fable?~~ Resolved: one key, `[effort] fable`, default
  `high` (R2, R3).
- ~~How does the `[effort]` table say "the builder of a Tier 2 change touching sensitive
  paths"?~~ Resolved: a key, `sensitive-builder`, whose test is fixed in `effort_for()` (R3).
- ~~Does a landing's builder fix keep the build's effort and model?~~ Resolved: yes, pinned from
  the vouched `runs/session-start.jsonl` row (R5).
