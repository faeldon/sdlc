---
id: 680
slug: static-set-drops-its-cpu-budget
tier: 1
impact: none
stage: shipped
created: 2026-12-30
opened: 2026-12-29T23:49Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-10
depends_on:
serves: [O7]
origin: self
fixes: [2026-12-30-10]
---

# 680 — The static set's test no longer asserts a CPU budget

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`tests/test_static_gate.py::test_the_set_passes_within_its_budget` runs the static set in a child
process and asserts it spent under `static_gate.BUDGET_S`, 5.0 CPU seconds, user and system. Its
docstring says "a busy machine stretches its wall-clock time, never its CPU (670 R16)". That
doesn't hold on a loaded machine:

- A suite tally build on 2026-12-30 failed on this test alone, 6.88 CPU seconds against 5.0, with
  11,412 other tests passing, while a builder and a gate ran. The rerun on a quiet machine passed.
- Timed twice the same day, minutes apart, the same eight passing tests took 3.1 s user and
  41.5 s system as a landing train started, then 1.3 s user and 0.04 s system.

So the test fails for reasons unrelated to the code, and it sits in the full suite, where it can
turn a round's or a landing's gate red. The person asked whether it is needed at all.

It buys little. `static_gate.offenders()` already refuses a test in the set that takes a fixture,
so none can start a process or build a scratch repo; the budget only adds protection against a
fixture-free test that is slow on its own, which shows as a slow first step of `check.sh`.

## Outcome

- No test asserts how much CPU or wall-clock time the static set's run spends, and `BUDGET_S` is
  gone from `tests/static_gate.py`.
- A test still proves the set's run passes and that it ran exactly the tests in `STATIC`: the
  rest of today's test, kept, under a name that no longer says "budget".
- `offenders()` and its tests are untouched: a fixture-taking test in the set is still refused.
- No docstring or doc still says the set's run is held under a budget: `tests/static_gate.py`'s
  and `tests/test_static_gate.py`'s module docstrings say what keeps the set small now.

- **Moves O7:** the harness loses a timing assertion that fails under load and guards little.

## Adds or removes

It removes: one assertion, one constant and the sentences that describe them. It adds nothing.

## Affected

- **Area:** the tests' own harness.
- **Files & components:** `tests/test_static_gate.py`, `tests/static_gate.py`. A grep of `tests`,
  `scripts`, `plugins`, `docs`, `AGENTS.md`, `README.md`, `check.sh` and `.sdlc/` on 2026-12-30
  found `BUDGET_S` and the budget's wording in those two files alone.
- **Downstream:** none: no host receives the tests.
- **Contracts:** none.

## Constraints

- The static set itself, `STATIC`, and where `check.sh` runs it don't change.
- The kept test still runs the set in a process of its own, so it still proves `pytest --static`
  selects and passes the set.

## Open questions

None.

## Approach

In `tests/test_static_gate.py`, drop the `os.times()` readings and the `cpu < BUDGET_S` assertion
from `test_the_set_passes_within_its_budget`, rename it for what it still proves (the set's run
passes and holds exactly `STATIC`), and reword its docstring and the module's. In
`tests/static_gate.py`, remove `BUDGET_S` and its comment, and reword the module docstring's last
sentence to say `offenders()` is what keeps the set static and small. Grep once more for
`BUDGET_S`, `budget` near the static set, and the old test name, in tests and docs, and fix any
mention. Nothing in `scripts/` changes.
