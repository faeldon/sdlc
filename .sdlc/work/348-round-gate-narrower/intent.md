---
id: 348
slug: round-gate-narrower
tier: 2
impact: none
stage: shipped
created: 2026-12-12
opened: 2026-12-12T09:23Z
updated: 2026-12-12
shipped: 2026-12-12
idea: [2026-12-12-12, 2026-12-10-8]
depends_on: [341]
serves: none
origin: self
---

# 348 — The round gate runs only the tests a change can reach

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A factory round's gate here is `./round-check.sh`, which runs the tests `.sdlc/round-tests.py`
picks from the round's diff. It picks far more than the diff can reach, and the files it adds
wrongly are the slowest in the suite: on 2026-12-12 the full suite took 21m40s, and
`tests/test_train.py` (31% of all test time, single tests 55–83s) and `tests/test_land.py` (12%)
were most of it. Round gates for 341–344, each a `retro.py` or docs change, took 20–22 minutes
and queued behind one gate slot.

Measured on `main` that day:

- **A doc path matches a parent folder's name** (rule "any other path"). `SDLC_CHANGED=docs/REFERENCE.md`
  selects `test_train.py`, `test_land.py`, `test_archive.py`, `test_factory_loop.py` and
  `test_autopilot.py`, because each holds the word `docs` somewhere (`test_train.py` says "the
  docs reviewer" in a comment), and none of them reads `REFERENCE.md` (2026-12-12-12).
- **A `scripts/retro.py` change selects `test_train.py`, `test_land.py` and `test_autopilot.py`**,
  which drive landings and never call the retrospective. Whether the name graph (rule b) or a
  process start (rule e) brings them in is not yet known (2026-12-12-12).
- **A diff that changes only a docstring or comment in a script** still marks its definition
  changed and selects every test its callers reach: 327-round-selector-runs-script measured a
  function-docstring edit to `factory.py` selecting 51 of 73 test files (2026-12-10-8).

## Outcome

- `SDLC_CHANGED=docs/REFERENCE.md` selects no test file that neither names `docs/REFERENCE.md` nor
  `REFERENCE.md`, beside `ALWAYS`.
- A `scripts/retro.py` change to a function no landing or train code reaches selects neither
  `test_train.py` nor `test_land.py`.
- A diff to a script that touches only a function's docstring or comments selects the tests a
  docstring can matter to, not the callers' tests: far fewer than 51 of 73 files for 327's
  `factory.py` example, with the figure in the spec.
- Every rule still widens on doubt: a path, a change or a start it can't read runs at least what
  it runs today, and the landing's gate (`./check.sh`, the whole suite) is unchanged.
- Each narrowing has a test in `tests/test_round_tests.py`
  that fails if it widens again, and one that shows a change that does reach a test still selects
  it.

## Affected

- **Area:** this repo's own round gate. Not shipped to a host.
- **Files & components:** `.sdlc/round-tests.py` (its rules and docstring), its tests, and
  `.sdlc/SDLC.md`'s *The gate and the slow gate* if it describes the rules.
- **Downstream:** every factory build round in this repo, and the gate slot every worktree
  shares. A host's `round_check` is its own and is untouched.
- **Contracts:** none of `AGENTS.md`'s invariants; `.sdlc/round-tests.py` is in `WIDEN`, so this
  change's own rounds run the whole suite.

## Constraints

- A narrower gate may only drop a test the diff cannot affect. A miss here lets a red build reach
  review and the landing's full gate, which still runs everything, so a miss costs a landing
  round, never `main`.
- Widen on doubt stays the selector's rule, and any error still prints `tests/`.
- No new dependency: the selector runs nothing but `git`.

## Open questions

- ~~Which parent folders still name what a test is about?~~ Resolved: folders below the top
  level still match (`skills/ship/`); the top-level folder never does, and a test that lists a
  folder runs for the files it lists (spec R1–R3).
- ~~Which rule brings `test_train.py` and `test_land.py` in on a `retro.py` change?~~ Resolved:
  rule (e), since `retro.py` has no `main()`; the reach isn't real, and a module bound by a
  loader is now judged by its reach (spec R5–R7).
- ~~Which tests can a docstring change matter to?~~ Resolved: the tests that read `__doc__` or
  source, which R9 selects, and none at all while a script reads a live docstring (spec R8–R11).
