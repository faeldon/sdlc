---
id: 338
slug: holding-module
tier: 2
impact: none
stage: shipped
created: 2026-12-11
opened: 2026-12-11T11:46Z
updated: 2026-12-12
shipped: 2026-12-12
idea: 2026-12-11-10
depends_on: [337]
serves: [O6]
origin: self
---

# 338 — The factory's hold and wait code has its own module

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Seed 2026-12-11-10, from the retrospective of 2026-12-11's Quality insight, and milestone M32.
`plugins/factory/scripts/factory.py` is the repo's hotspot: 10,784 lines (+885 in the window),
touched by 15 of the last 30 changes. The code that decides what a build waits on and holds it
there (291 waits until dependencies land, 294, 302 and 303 the approving hold and its release) is
where follow-ups keep landing: blame matched 291's lines in 294, 302, 303, 309, 315 and 330.

That code is one seam, spread through `factory.py`:

- what a change waits on: `waits_on()`, `dep_states()`, `depends_ids()`, `_change_trees()`, and
  the overlap measure under it (`named_paths()`, `named_symbols()`, `symbol_spans()`,
  `_code_spans()`, `_md_spans()`, `_string_after()`, `_hunks()`, `overlap_of()`, `_names_span()`,
  `_tracked()`, `change_texts()`);
- the hold's record and question: `HELD`, `HELD_RE`, `RELEASED_RE`, `HOLD_POLL`, `HOLD_WAIT`,
  `HOLDS`, `held()`, `held_record()`, `held_approves()`, `held_question()`, `wait_text()`,
  `wait_lines()`;
- its release and wait: `release_state()`, `spend_hold()`, `hold_release()`, `_pause()`,
  `hold_wait()`, `cmd_hold()`, `cli_hold()`.

So a change to how a hold reads or releases reopens the whole of `factory.py` for every
reviewer, and its tests are spread with it: 29 hold and wait tests sit in `tests/test_factory.py`
beside unrelated cases (the seed named `test_train.py` and `test_land.py`, but most of the hold's
cases are in `test_factory.py`). M30 did the same for the evidence, park and readiness code (292,
293, 312); `parking.py`, `evidence.py` and `run_state.py` are the pattern.

## Outcome

- A new `plugins/factory/scripts/holding.py` holds the hold and wait seam, loaded by path and bound
  to a live view of `factory.py`'s globals as `parking.py` and `run_state.py` are, its docstring
  its contract. Which names move follows `tests/test_modules.py`'s rule: a function moves when only
  code in the new module calls it; anything `factory.py`, `landing.py`, `autopilot.py`,
  `run_state.py` or `parking.py` also calls stays, or is reached as `holding.<name>`.
- Behaviour is unchanged: every existing test passes, with only the edits a move needs (a name
  reached as `factory.holding.<name>`, a test moved to a new file), and no assertion changed.
- The hold's tests move to a file of their own, `tests/test_holding.py`, out of
  `tests/test_factory.py` and wherever else they sit, and `tests/test_modules.py` pins the new
  module's line as it does the others'.
- `factory.py` is smaller by the seam's lines, and the change's notes give before and after.
- Core's copies that pin `factory.py` names (`scripts/factory_records.py`, the board's) still pin
  the same text, wherever it now lives.
- **Moves O6:** a change to a hold reads one module and one test file, so its review checks what
  it changes, not a 10,000-line file.

## Affected

- **Area:** the factory's script layout
- **Files & components:** `plugins/factory/scripts/factory.py`, a new
  `plugins/factory/scripts/holding.py`, `tests/test_modules.py`, `tests/test_factory.py`, a new
  `tests/test_holding.py`, `tests/factory_helpers.py` if a helper moves, `AGENTS.md` and
  `plugins/factory/README.md` where they name where the code lives
- **Downstream:** `start`, `hold`, `fresh`, `seed`, `open-seed`, the landing's release report,
  autopilot, the board and `status` (which read `runs/held.md` through core's copies)
- **Contracts:** modules loaded by path, never imported, bound as `factory.<name>`
  (`tests/test_modules.py`); `factory.py` never imports `sdlc.py`; core's pinned copies of
  `factory.py`'s records and regexes; the scripts run on Windows (no top-level platform import)

## Constraints

- No behaviour changes: a pure move, plus the loader and the docstrings.
- No other refactor rides along: what stays in `factory.py` is untouched beyond the move.
- Every pin `tests/test_modules.py` and the core copies hold still passes, with the pin pointed at
  the new home where it must be.

## Open questions

- ~~Does the overlap measure (`symbol_spans()` and its helpers) belong with the hold, or is it shared enough (the landing's overlap, `ready`'s `overlaps`) that it stays in `factory.py`?~~ Resolved: it moves: only `waits_on()` and its own helpers call it (spec R1).
- ~~Which constants move: the hold's own (`HELD`, `HOLD_POLL`) or do they stay in `factory.py`, as `run_state.py`'s docstring keeps every constant there for the pinned copies?~~ Resolved: none move; every constant stays in `factory.py` for the pins (spec R4).
- ~~Which of the window's hold tests in other files (`test_autopilot.py`, `test_board.py`) move, and which stay because they test their own file's behaviour?~~ Resolved: all of `tests/test_factory.py`, renamed whole; the rest test their own file's behaviour and stay (spec R6).
