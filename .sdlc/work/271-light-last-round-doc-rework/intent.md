---
id: 271
slug: light-last-round-doc-rework
tier: 2
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T10:55Z
updated: 2026-12-04
shipped: 2026-12-04
idea: 2026-12-04-50
depends_on:
serves: [O6]
origin: self
---

# 271 — A light run's last round can rework a doc-only kept change

## Problem

At the light depth a run has 2 rounds, so a change the arbiter keeps in round 2 is never reworked:
`loop_state()` (`plugins/factory/scripts/run_state.py`) marks the run exhausted once its last
complete round keeps a change, and the approver escalates. On 2026-12-04, 258 escalated over one
README word ("ready to ship" → "ready to land"), costing the person a `decide` and a look.

## Outcome

- A light run whose last round keeps only changes to docs (paths the docs reviewer reads, never
  code or tests) gets one more rework and a docs-only review instead of exhausting.
- Full depth, and any kept change to code or tests, exhausts as today.
- Tests: a light run whose last round keeps a README edit gets the extra round; one keeping a code
  edit exhausts.
- **Moves O6:** a change stops for its person over a judgement, not a word.

## Constraints

- Changes the rounds build's question approves, so Tier 2.
- `verdicts` decides from the rounds alone: what counts as a doc comes from the paths, never an
  agent's judgement.

## Open questions

- ~~Does build's question name the extra round?~~ Resolved: yes, only where it can happen (spec R11).
- ~~Is the extra round counted in `max_runs`?~~ Resolved: no; the docs round is offered only when `[light] rounds < rounds`, so `max_runs()` already bounds it (spec R12).
