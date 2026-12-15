---
id: 387
slug: xdist-worksteal
tier: 1
impact: none
stage: shipped
created: 2026-12-15
opened: 2026-12-15T07:44Z
updated: 2026-12-15
shipped: 2026-12-15
idea:
depends_on:
serves: none
origin: self
---

# 387 — Run the suite with xdist's worksteal so no worker sits idle at the end

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The gate runs the suite as `pytest -q -n "${SDLC_CPUS:-auto}"` (`check.sh`, `round-check.sh`) and
CI's Linux job as `pytest -q -n auto`, all with xdist's default `--dist load`, which deals tests
out up front and never rebalances. After 385 landed, a 2026-12-15 run on 10 cores spent 5,133 s
inside tests but took 647 s of wall time: 79% efficiency, about 134 s of idle per worker while the
last workers finished. The same suite on the same machine with `--dist worksteal`, where an idle
worker takes queued tests from a busy one, took 616 s at 92% efficiency (6,302 passed). Every
landing's tip gate, every build round's gate and every CI run pays the difference.

## Outcome

- `check.sh` and `round-check.sh` run pytest with `--dist worksteal`, as does CI's Linux job; the
  Windows job (`-m portable`, no `-n`) is unchanged.
- `./check.sh` passes, and the round-check tests that pin its command line expect the new flag.
- A `-n auto` run of the whole suite on the 2026-12-15 machine takes less wall time than with
  `--dist load` (647 s), recorded in `notes.md` with both figures.

## Affected

- **Area:** the repo's own gate; no plugin script changes.
- **Files & components:** `check.sh`, `round-check.sh`, `.github/workflows/check.yml`,
  `tests/test_round_tests.py` (the expected command lines at `:1595` and `:1623`), and the
  `retro.test_times` command in `.sdlc/config.toml` if it should match; `AGENTS.md` and
  `docs/CONTRIBUTING.md` where they quote the pytest line.
- **Downstream:** every gate here: the factory's round and landing gates, `/sdlc:ship`, CI.
- **Contracts:** none; `check.sh`, `round-check.sh` and `.github/workflows/` are
  `[review] sensitive`, so the change gets the full review.

## Constraints

- The gate still runs every test it runs today: only the order and the worker each test lands on
  change.
- Tests must not depend on order or on sharing a worker (already a rule under xdist): worksteal
  moves tests between workers more than `load` does, so an order dependency it exposes is a bug
  to fix, not a reason to keep `load`.
- `pytest-xdist >= 3.2` (worksteal's first release); the repo has 3.8.0, and `pyproject.toml`'s
  floor (`>=3`) rises to match.

## Open questions

- Does worksteal still pay at a gate's share (`SDLC_CPUS`, e.g. 7 of 10 slots) as it does at
  `-n auto`?
- One run each: is the 31 s gap steady across runs, or within noise?
- Should `retro.test_times` switch too, given the retrospective compares test times across runs
  and a change of scheduler moves them?

## Approach

Add `--dist worksteal` to the pytest line in `check.sh` and `round-check.sh` and to CI's Linux
`pytest` step; raise `pytest-xdist` to `>=3.2` in `pyproject.toml`'s `dev` group; update the two
pinned command lines in `tests/test_round_tests.py`, and the quoted line in `AGENTS.md` and
`docs/CONTRIBUTING.md` where it appears. Measure one `-n auto` run before and after on the same
machine and record both in `notes.md`.
