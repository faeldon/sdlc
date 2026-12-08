---
id: 321
slug: fast-round-gate
tier: 2
impact: minor
stage: shipped
created: 2026-12-08
opened: 2026-12-08T02:15Z
updated: 2026-12-08
shipped: 2026-12-08
idea: 2026-12-08-17
depends_on: [310, 312, 313, 317]
serves: [O3]
origin: self
---

# 321 — A build round's gate runs only what the round's diff can affect

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Every factory gate runs the base branch's `[commands] check` in full. Here that is `./check.sh`:
ruff, the formatter check, 3,039 tests across the machine's cores, and two `claude plugin validate
--strict` runs. A round gate took a median of 305 s on its own last window (retrospective of
2026-12-07) and 7 to 10 minutes on 2026-12-08 with ten builds sharing the machine, and a builder
may pay it up to three times a round (a gate and two fixes). The slot it holds is shared, so every
other change's gate waits behind it. Yet a round's diff touches a few files, and most of the suite
exercises code the round never changed (2026-12-08-17).

## Outcome

- A build round's gate runs a fast check: ruff and the formatter on the changed files, the tests
  that import or exercise what the diff changed (found from the import graph, not guessed), a small
  always-run set (the skills', nothing-local, doc-shape and module-boundary tests), and the two
  validates; on this repo it finishes in under 60 s for a typical round.
- The full check still runs where it guards the base branch: the landing train's tip gate and the
  build check it may run, and CI, unchanged, so nothing reaches `main` less checked than today.
- How the fast check is chosen is the host's: a new key beside `[commands] check` names it, read
  from the base branch alone, and a host that sets none gates every round with `check` as today.
- A round whose fast check misses a failure that the landing's full gate then catches is counted,
  and the retrospective shows how often it happens.
- **Moves O3:** a round's gate is short enough that a change rarely waits on another's, and a
  builder's fix loop takes seconds, not minutes.

## Affected

- **Area:** the factory's gate (`factory.py gate`, `_run_check()`), the base branch's
  `[commands]`, this repo's own check script, the hand gate
- **Files & components:** `plugins/factory/scripts/factory.py`, `scripts/sdlc.py` (`CONFIG_KEYS`,
  the hand gate), `.sdlc/config.toml`, `check.sh` (or a script beside it), `docs/REFERENCE.md`,
  the factory README, tests
- **Downstream:** every factory gate in every host that sets the new key; the landing train's tip
  gate; the retrospective's gate figures
- **Contracts:** the gate is the base branch's command, never the change's own copy, so a change
  can't lighten its own gate; `check.sh` and the workflows are `[review] sensitive`; a host with
  no new key behaves exactly as today

## Constraints

- The landing tip and CI never run less than today.
- A round can't choose its own fast check: the key and its script come from the base branch.
- No test is skipped by the full check.

## Open questions

- Does the factory pass the changed paths to the fast check (an argument or an environment
  variable), or does the check compute them from the merge base itself?
- Which tests are "always-run", and does the import-graph map live in a script the repo owns or in
  the plugin?
- Does the hand gate (`sdlc.py gate`) run the fast check or the full one?
