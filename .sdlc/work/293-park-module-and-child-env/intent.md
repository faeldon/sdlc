---
id: 293
slug: park-module-and-child-env
tier: 2
impact: none
stage: shipped
created: 2026-12-07
opened: 2026-12-07T08:11Z
updated: 2026-12-07
shipped: 2026-12-07
idea: 2026-11-22-45
depends_on:
serves: [O6]
origin: self
---

# 293 — The factory's park and readiness code has a module of its own, and every host command it starts gets an explicit env

## Problem

The retrospective of 2026-11-22 asked for the autopilot, park and readiness code to leave
`plugins/factory/scripts/factory.py`, behind one helper that starts every child process with an
explicit env, because 216 (autopilot) was reopened by five later changes and two of its important
findings were the same fault: a child process started without `env=` (F1 in `_claude`, F9 in
`_run_check`). Since then the autopilot loop has moved to `autopilot.py` and the evidence code to
`evidence.py` (292, the first step of M30), but `factory.py` is still 9,649 lines, and what the seed
named is still in it:

- **The park:** `PARK_MINUTES` and `_park()` (~778), and `PARKED`, `park_fields()`, `park_text()`,
  `read_park()`, `capped_park()`, `park_now()`, `cmd_park()` and `cli_park()` (~4794–5230).
- **Readiness:** `cmd_ready()`, `cli_ready()` and `ready()` (~7304–7330).
- **Host commands started four ways:** `_run_check()` (~4772) passes `env=`, through
  `share_env()`. `_claude()` (~6148) passes `agent_env()`. But three run a host's own command with
  the environment they inherit: `_run_setup()` (~8852, `[commands] worktree_setup`), `_serve()`
  (~9213, `[ui] serve`) and `shots()` (~9266, `[ui] shoot`). Each is safe today only because
  `take_markers()` strips the run markers from `factory.py`'s own environment as it starts. A
  fifth caller added the same way would get it right only by remembering that.

## Outcome

- The park and readiness code lives in its own module under `plugins/factory/scripts/`, loaded by
  path and bound live as `landing.py`, `autopilot.py` and `evidence.py` are. Its docstring is the
  contract for parking (the host's busy answer, the retry, the deadline the base branch caps) and
  for what `ready` lists.
- `factory.py` keeps only the calls into it, and every behaviour is unchanged: the same
  `runs/parked.md`, the same refusals in the same words, the same `ready` output, the same `start`
  and `verdicts` fields.
- One helper in `factory.py` builds the environment for every host command and agent session the
  factory starts: the check, the build, the setup, the UI server, the screenshot command, and
  `claude`. A test fails when any `subprocess.run` or `Popen` that runs a host command or `claude`
  passes no `env=`, or passes one not built by that helper.
- The factory README and AGENTS.md point to the new module's docstring instead of restating the
  park's rules, and `tests/test_modules.py` and `tests/test_windows.py` know the new module.
- The suite passes with no test removed, skipped or renamed.
- **Moves O6:** the code behind the factory's parks and its host commands can be changed without
  reopening the whole of `factory.py`, and a new host command can't inherit the run's markers by
  accident.
