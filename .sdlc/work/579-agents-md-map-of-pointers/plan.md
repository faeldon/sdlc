# 579 — Plan

> Tier 1, written because the Approach touches AGENTS.md and several docstrings.

## Files to change

- `AGENTS.md`, `## Architecture` only: each large block cut to its boundary, the rule no one
  function shows, and its pointer. `## Invariants the tests enforce` is untouched.
- The docstrings a cut block points at, only where one lacks a detail the map held, the detail
  moved in the map's words: `scripts/sdlc.py`, `scripts/closing.py`, `scripts/updates.py`,
  `scripts/retro.py`, `scripts/board.py`, `plugins/factory/scripts/factory.py`,
  `plugins/factory/scripts/autopilot.py` and the like, found block by block.

Reused, not re-derived: the docstrings and doc sections each block already names.

## Work order

One slice per block, largest first: *Writes before a WAIT*, *The factory*, *Landing through a pull
request*, *Updates*, *Retrospectives*, *Autopilot*, *Closing*, *Setup*, *Modules loaded by path*,
*The board*, *The register*, *Ship*, then smaller trims to reach about 300 lines. For each: find
every sentence cut at the pointer's target (`grep` the docstring or doc); move what isn't there;
keep every phrase a test pins (listed below); rerun the tests that read AGENTS.md.

Phrases the tests pin in AGENTS.md (`tests/test_modules.py`, `test_factory_seed.py`,
`test_skills.py`, `test_host_cases.py`, `test_factory_docs.py`, `test_feature_map.py`): each
factory module's file name; `evidence.py`, `parking.py`, `holding.py`, `machine_pool.py`,
`child_env()`, `host_env()`, `git_env()`; the seven core modules in *Modules loaded by path*;
`SHIP_MARKER`, `UPDATE_CACHE`, `CI_CACHE`, `PR_CACHE`, `REGISTER_CACHE`, "five writes made with no
WAIT", "review rounds" and "hash-object -w" in *Updates*; the factory paragraph's "What sdlc reads
and writes of the factory's", `worktree_setup` and `open-seed`; `.sdlc/reports/seeds/` and
"/sdlc-factory:build <register id> …"; "train --run", "--cancel", "run lock"; "[land] probe",
"SDLC-PROBE:"; "base branch" in the skills' cases block; each `sdlc:<agent>` and "four more core
agents, …"; every backticked constant spelled as the code spells it.

## Tests

No new test: the Approach adds no behaviour, and `test_agents_md_architecture_stays_a_map`
already holds the caps. The outcome's line count is shown by a count of the section in the
report. The tests that read AGENTS.md prove the pinned phrases stay.

## Rollback

Docs and docstrings only; `git revert` undoes all of it.
