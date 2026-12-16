---
id: 386
slug: cheap-tests
tier: 2
impact:
stage: dropped
created: 2026-12-15
opened: 2026-12-14T23:04Z
updated: 2026-12-16
dropped_at: plan
idea:
depends_on: [385]
serves: none
origin: self
---

# 386 — Make the cheap test the default: a shared fixture repo and a git-process budget per test

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Nothing steers a new test towards the suite's cheap paths, so each change can make the gate
slower without anyone noticing. The 2026-12-15 profile counted 274,170 subprocesses in one
`-n auto` run, 23.9k (9%) of them the tests' own setup: `git init`, `add` and `commit` building a
fresh repo for every test. The suite already has cheap paths, but each is opt-in: in-process
landing steps (`tests/in_process.py`) are enforced only in `test_train.py` and `test_land.py`; the
shared helpers (`tests/factory_helpers.py`, `drive_train`) are used where someone remembered them;
and one scenario alone carries a git-call bound (`STEP_GIT_BOUND`, `test_train.py:4528`). The
builder's brief (`plugins/factory/agents/builder.md`) says to test first and prefer real code, but
nothing about what a test costs, and the test reviewer checks what tests prove, not their price.
211 tests take over 5 s each in the parallel run; none of them was flagged when it was written.
385 makes the product's git memo the default for code a test runs; this change does the same for
the tests' own scaffolding.

## Outcome

- Tests that need a repo copy one built once per session instead of building their own, and the
  suite's own setup git calls fall well below 23.9k a run, measured as 385 measures.
- Every test is held to a git-process budget by the gate: a test over it fails, naming its count
  and the budget, unless it carries a marker with its reason, so the cost of a new test is decided
  when it is written, not found in a later profile.
- `docs/CONTRIBUTING.md` has a section on writing a test that names the fixture repo, the helpers,
  in-process mode and the budget, which the builder reaches through `AGENTS.md`.
- `./check.sh` passes, and the suite's wall time under `-n auto` is lower than after 385, recorded
  before and after.

## Affected

- **Area:** the test suite's own harness; no plugin script changes.
- **Files & components:** `tests/conftest.py` (the session fixture repo, the budget hook, its
  marker), the test files whose setup moves to the shared repo (`test_train.py`, `test_retro.py`,
  `test_land.py`, `test_archive.py`, `test_board.py` first, by spawn count), `tests/test_suite_shape.py`
  or a sibling for the budget's own tests, `pyproject.toml` (the new marker), `docs/CONTRIBUTING.md`,
  and `AGENTS.md`'s *Invariants the tests enforce*.
- **Downstream:** everyone and every agent writing a test here, the factory's builder included;
  every gate (`./check.sh`, `./round-check.sh`, CI's Linux and Windows jobs).
- **Contracts:** *The scripts run on Windows* (the shared repo and the hook must work in the
  `portable` set); `test_suite_shape.py`'s rule that a test's fixtures are used; the tests run in
  parallel under xdist, so a shared repo must never be written by two tests.

## Constraints

- A test must still never depend on running alone or in order: a shared repo is copied per test,
  never mutated in place.
- No test may read the person's global or system git config (`test_suite_shape.py`); the template
  is built under the same isolation `conftest.py`'s `git_identity` sets.
- The budget counts processes, not seconds, so it gives the same answer on any machine.
- Real-process tests (`real_processes`) keep proving their boundaries; the budget names them, it
  doesn't push them in-process.
- Lands after 385, whose figures set the budget.

## Open questions

- One budget for every test, or one per file or marker? What figure, from 385's after-count?
- Does the budget count only git, or every subprocess (a host's check, `uv run --script`)?
- Should a test over budget fail at once, or warn first for one release while the slowest are
  moved?
- How many existing tests move to the shared repo in this change, and which are marked as
  exceptions instead?
- Should the builder's brief or the test reviewer's name the budget too, or is the gate's failure
  message enough?

## Dropped

Superseded. Its premise, 23.9k setup git calls per run, was measured before 396 moved the tests' git starts to posix_spawn (suite −35%), and the savings the 2026-12-16 read of test_train, test_retro and test_land actually found are filed as their own seeds: 2026-12-16-2 (the repeated stack-conflict walk in test_train), 2026-12-16-3 (retro's repeated reads) and 2026-12-16-4 (the train's plain reading). Its spec and plan also predate the round selector's deletion.
