---
id: 299
slug: module-tidy-up
tier: 1
impact: patch
stage: shipped
created: 2026-12-07
opened: 2026-12-07T09:35Z
updated: 2026-12-07
shipped: 2026-12-07
idea: [2026-12-07-18, 2026-11-22-21, 2026-12-07-23, 2026-12-07-25]
depends_on: [294, 295, 300, 301]
serves: [O6]
origin: self
fixes: [2026-12-07-18]
---

# 299 — The factory's modules are all under the Windows rules and the heat indicator, and the park's copies read their source

## Problem

Splitting `factory.py` into modules left loose ends that the reviews of 292 and 293 filed:

- `tests/test_windows.py`'s `SCRIPTS` lists neither `plugins/factory/scripts/run_state.py` nor
  `autopilot.py`, nor `scripts/board.py` and `scripts/factory_records.py`, so their encodings,
  `newline="\n"` writes and imports are never checked (2026-12-07-18).
- `.sdlc/function-heat.py`'s `FILES` leaves out `evidence.py` (and now `parking.py`), so the most
  reworked code drops out of the retrospective's heat indicator (2026-12-07-19).
- Core's prose still names `factory.py` as the home of the park's code: `factory_records.py`'s
  `read_park()` and `capped_park()` docstrings and the comment above `sdlc.py`'s
  `_park_deadline_at()` (2026-12-07-23).
- `AGENTS.md` says `gate` and `check` are the only places the factory runs a host's command, apart
  from `open-seed`'s setup; `shots` also runs `[ui] serve` and `[ui] shoot` (2026-12-07-25).
- `read_park()` in `factory_records.py` and `parking.py` takes `RESOURCE:` and `HOLDER:` as written,
  so a hand-edited `runs/parked.md` with a control character reaches `status` on the terminal
  (2026-11-22-21).
- Two refactor nits: `specifying()` repeats the read-text-if-file pattern three times
  (2026-11-20-13), and `_write_ci_cache` and the update cache each format a UTC time by hand
  (2026-11-22-3).

## Outcome

- Every Python script under `scripts/` and `plugins/factory/scripts/` is in `SCRIPTS`, and a test
  fails when a new one isn't.
- `function-heat.py` reads every factory module.
- The park's copies and comments name `parking.py`, and AGENTS.md names every place the factory
  runs a host command.
- A control character in a park's resource or holder never reaches `status` or the board, in either
  reader, with a test.
- `specifying()` and the two cache writers share a helper each, with no change in what they write.
- The suite passes, and any rule the newly covered scripts break is fixed, not exempted.

## Approach

Nits taken in: 2026-12-07-19, 2026-11-20-13, 2026-11-22-3.

- Add the four scripts to `SCRIPTS` and a test that globs both script folders against it; fix
  whatever the Windows rules then find in them.
- Add `evidence.py` and `parking.py` to `FILES`.
- Strip control characters in both `read_park()` copies the same way, keeping the pinned copies
  equal (`tests/test_modules.py`), with a test feeding an ESC.
- Reword the docstrings, the comment and AGENTS.md's sentence; no behaviour moves.
- Factor the read-text-if-file helper inside `factory_records.py`, and one UTC-stamp helper in
  `sdlc.py` used by both caches.
- **Moves O6:** the factory's modules are held to the same checks as the code they came from.
