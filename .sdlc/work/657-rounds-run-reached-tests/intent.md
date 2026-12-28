---
id: 657
slug: rounds-run-reached-tests
tier: 2
impact: none
stage: shipped
created: 2026-12-28
opened: 2026-12-28T04:46Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-17
depends_on:
serves: [O5]
origin: self
---

# 657 — A round runs only the tests its changed files reach

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A round gate (`./check.sh --round`, locally or `--remote`) narrows by file group alone:
`round_gate.deselect()` (`tests/round_gate.py:62-81`, called from `tests/conftest.py:157-169`)
leaves out only the `tmp_path` tests of the three files in `TRIGGERS` when `SDLC_CHANGED` names
none of their triggers. Nothing selects per test. So a round runs a median 0.70 of the suite
whatever the change touched.

A measurement over 87 changes and 178 round attempts (556-644) mapped each of the suite's 11,096
tests to the files it reads (coverage contexts per test, and an audit hook on file opens in-process
and in Python children). Selecting, within today's `--round`, only the tests whose mapped files
meet the change's paths takes the median to 0.60: 4-shard billed time 27.1 to 21.0 minutes a run,
wall 7.3 to 5.7, about $9.6 a window, and a local round about 1.5-2 minutes shorter. It escaped
nothing today's `--round` doesn't: every red round was still caught, and the landing tip, which
stays full, is where the rest surface (17 of 19 red tips were base drift, train interactions or
flakes no round catches). File impact alone, without `TRIGGERS`, selects 0.68: the saving lives
only in the intersection.

The remote runner can't narrow today either: it is given only `SDLC_CHANGED`'s trigger lines
(`reduced_changed()`, `tests/remote_gate.py`), and `split()` weighs whole files.

## Outcome

- Under `--round`, with a current map and `SDLC_CHANGED`, a test whose mapped files don't meet the
  changed paths is deselected, on top of `round_gate.deselect()`; one that does is kept.
- Nothing narrows, and the run is exactly today's `--round`, when there is no map, the map won't
  read, its commit isn't an ancestor of the round's fork point, it is older than the age limit,
  `SDLC_CHANGED` is unset, or a changed path is one the map doesn't know or one that reaches
  everything (the gate's own files, `conftest.py`, `check.sh`, `pyproject.toml`, `uv.lock`, the
  map builder).
- A test the map lacks always runs; the static tests (`tests/static_gate.py`'s `STATIC`), the shape
  files and the tests the map flags as reading the whole repo are never narrowed.
- Plain `./check.sh`, `--full`, `--failed`, `--static` and `--rest` select exactly as today; `--rest`
  stays the complement of the `TRIGGERS` leave-out, and a test refuses `land_rest` in this repo's
  config while rounds narrow, so no landing stands on a narrowed round.
- The remote round narrows as the local one does: the scratch commit carries the map and the full
  changed list (temp index only, as `carry_times()` carries the times), the runner selects the same
  tests from them, and `split()` weighs each file by its selected tests' seconds, keeping 653's
  `BROWSER_FILES` pin. A carry that fails leaves the runner un-narrowed. `gate.yml` is unchanged.
- The map is built by hand, from a fresh checkout of the base branch, by a new
  `tests/impact_map.py build`, into the git common dir (never the tree), recording its commit and
  time; nothing in `check.sh`, a gate or a runner builds it.
- Tests fail without each of the above; the docs (`check.sh`'s header, `round_gate.py`'s docstring,
  `docs/CONTRIBUTING.md` *The gate* and *The round gate off this machine*) say what a round leaves
  out, how to rebuild the map and when.

## Adds or removes

Adds per-test selection to a round, a map builder run by hand, and the map as state in the git
common dir. Removes nothing; with no map the gate is today's.

## Affected

- **Area:** this repo's own test gate: the round and its remote shards.
- **Files & components:** new `tests/impact_gate.py`, `tests/impact_map.py` (with its audit hook),
  `tests/test_impact_gate.py`; `tests/conftest.py` (132-169), `tests/remote_gate.py` (`split`,
  `shard_command`, `shard`, the scratch commit, the docstring), `check.sh` (comments),
  `tests/round_gate.py` (docstring), `.sdlc/config.toml` (comment), `docs/CONTRIBUTING.md`.
- **Downstream:** every factory round gate and every builder `check` in this repo. No host: nothing
  under `scripts/`, `plugins/`, `defaults/`, `guide/` or `templates/` changes, and `gate.yml` stays
  as the mirror holds it.
- **Contracts:** 484's `--round`/`--rest` pair (`--rest` runs exactly what `--round` left out); the
  landing tip stays full (no `land_rest`, `land_rest_for()` in `train.py`); 571's remote round runs
  what the local one would; the factory's gate record digests only `SDLC_CHANGED`, so the map is
  state it doesn't see; `check_workflow()` falls every remote round back when `gate.yml` differs
  from the mirror's.

## Constraints

- No new dependency in the `dev` group or on the runners: the builder runs under
  `uv run --group dev --with coverage`.
- The map never lives in the tree or a commit but the scratch commit's temp index.
- Fixed 4 shards: no `gate.yml` edit, so the mirror needs no update.

## Open questions

- ~~Intersect with `TRIGGERS` (x-file, 0.60) or replace `TRIGGERS` with the map?~~ Resolved: intersect (spec R1); `TRIGGERS` stays as it is.
- ~~The map's age limit?~~ Resolved: 2 days, `impact_gate.MAX_AGE` (spec R3), rebuilt by hand.
- ~~A static scan of each test's source beside the hook?~~ Resolved: no source scan; only R8's module import closure (spec R8, Alternatives rejected).
- ~~Adaptive shard count?~~ Resolved: no; 4 fixed shards and `gate.yml` unchanged (spec R14).

## Approach

<Tier 2: the spec says how.>
