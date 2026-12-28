---
id: 646
slug: check-runs-static-tests-first
tier: 1
impact: none
stage: shipped
created: 2026-12-28
opened: 2026-12-28T01:47Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-7
depends_on:
serves: [O5]
origin: self
---

# 646 — check.sh runs its static budget and shape tests first

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A handful of this repo's tests read files and nothing else: the skill budgets in
`tests/test_skills.py` (`test_setup_s_skill_stays_under_its_budget`, `test_tune_s_side_file_stays_short`,
`test_ship_s_skill_stays_under_its_budget`, `test_the_factory_build_and_land_skills_stay_under_their_budgets`,
`test_the_supervisor_s_prose_stays_under_its_budgets`), AGENTS.md's shape in
`tests/test_feature_map.py` (`test_agents_md_fits_100_columns`, `test_agents_md_architecture_stays_a_map`)
and the repo's term scan, `tests/test_nothing_local.py::test_nothing_in_the_repo_is_forbidden`. They
take about 1.5 s together, but `./check.sh` runs them inside the whole pytest run, and its remote
form (`--remote`, `tests/remote_gate.py run --full`) waits for every shard. So a change rebased past
one of them learns it only from a red landing gate (about 10 m) and a bisect.

Checked on the landing records of the newest ~90 closes (2026-12-28): 9 of 16 red tip gates would
have been avoided by these tests, about 5 distinct defects (561's 400-line map three times, 561's
columns, 555's land budget, 581's columns, 594's budget and the two reds it set off), about 9,160 s
of red gate and bisect over four days. None since 2026-12-26, but the headroom is thin: the factory's
build `SKILL.md` is 38 bytes under its 31,700 ceiling, and AGENTS.md's longest line is exactly 100
columns.

## Outcome

- `./check.sh`, in every form but `--failed` with named ids and `--rest`, runs the static set first,
  after ruff and before any pytest run or remote gate: `pytest -q --static`, which keeps only the
  set's tests. A red there ends the check before the suite or the remote starts.
- Under `--remote` (`land_remote`, `round_remote`), a red static step never reads as the remote's
  verdict: no gate record says `Remote: <key>` for a run the remote never started.
- The set is named in one place (a tuple of test ids beside `tests/round_gate.py`'s tables, or a
  `tests/static_gate.py` of its own) and kept small and static by guard tests: each id exists; none
  takes `tmp_path` or another fixture that builds a scratch repo or runs a subprocess; the set runs
  in under 5 s.
- Tests fail when the step is removed or reordered: `check.sh` runs `--static` before
  `remote_gate.py run` and before the full pytest, and `conftest.py`'s `--static` keeps exactly the
  set; the guard fails on a planted `tmp_path` test in the set.

## Adds or removes

Adds one pytest option and one step to `check.sh`, a few lines each, plus a named set. Nothing
underneath does it: ruff already runs first and catches its own findings in under a second, but
these tests are pytest's; making the budgets roomier would remove the reds by removing what they
guard (reading cost, the map's shape). A factory step at stack time was turned down: nothing runs
between a train's stack and its tip gate, so the gate's own first step sees the same tree, with no
factory change.

## Affected

- **Area:** this repo's own gate: `check.sh` and the tests' helpers; nothing the plugin ships to a
  host.
- **Files & components:** `check.sh` (its header comment and the step), `tests/conftest.py`
  (`--static` beside `--round`, `--rest` and `--failed`), the set's home (`tests/round_gate.py` or
  `tests/static_gate.py`), guard tests (`tests/test_round_gate.py` or a new file), and
  `docs/CONTRIBUTING.md`'s *The gate* if it lists the check's steps.
- **Downstream:** every gate this repo runs: `check`, `round_check`, `round_remote`, `land_remote`,
  `bisect_check`, `bisect_remote`, CI's `check.yml` if it runs `./check.sh`, and the remote gate's
  workflow if it calls `./check.sh` on the runner. The factory reads only a gate's exit and tail.
- **Contracts:** `[commands]` keys keep their meaning; `check.sh`'s exit 75 means the remote
  couldn't run (567, 572), and the factory then runs the local command.

## Constraints

- The set stays static and small: no scratch repo, no subprocess, under 5 s; the guard enforces it.
- `--failed` with named ids and `--rest` keep running only what they run today.
- A red static step under `--remote` must not be recorded as the remote's verdict, and must not
  start the remote (no runner minutes spent on a known red).
- Windows: `check.sh` is `sh`; nothing here adds a platform-specific import.

## Open questions

- How does a red static step under `--remote` avoid a `Remote:` line? Recommended, not decided:
  exit 75 with one line saying the static tests are red here and the remote wasn't started; the
  factory then records `Fallback: <that line>` with no `Remote:` and runs the local command, whose
  own static step is red in about 2 s and decides the attempt. The cost is about 2 s and one
  fallback counted that was no outage: check whether `retro`'s or the board's remote-fallback
  figures would count it, and say so in the change. The alternative, a new exit the factory reads,
  touches the factory's gate code for one repo's need.
- Does `tests/remote_gate.py`'s `test_a_full_run_s_shards_hold_the_whole_suite` belong in the set?
  Recommended, not decided: no; it failed only on the runner (576), so a local static step passes it.

## Approach

Name the set (8 ids or so, those above) in one tuple; add `--static` to `tests/conftest.py`'s
`pytest_addoption` and `pytest_collection_modifyitems`, keeping only the set and refusing it beside
`--round`, `--rest` or `--failed`; in `check.sh`, after ruff and format and after the `--rest` and
named `--failed` exits, run `uv run --quiet --group dev pytest -q -p no:cacheprovider --static`
(no xdist: the set is too small to spread) before the remote branch and before the full pytest, and,
under `--remote`, turn its red into the hand-back the open question settles. Guard tests: each id
resolves to a collected test, none requests `tmp_path` or the scratch-repo fixtures, the set's run
stays under 5 s, and `check.sh` runs the step before `remote_gate.py run` (a text check on the
script, as the round gate's tests check `check.sh`). Update `check.sh`'s header comment.
