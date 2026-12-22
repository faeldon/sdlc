---
id: 524
slug: status-gives-the-orientation
kind: plan
created: 2026-12-22
updated: 2026-12-22
---

# 524 — /sdlc:status gives the orientation report, with more when the factory is enabled · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/run_records.py`: `train_members(text)`, a pure function beside `train_order()`: the
  train's order, each change with `member_state()`'s answer, or None for a text `read_train()`
  refuses. An `order` item that is no name, or an entry that is no table, never raises. The
  `TRAIN_STATE` comment, which says core reads only the `order`, is corrected.
- `scripts/sdlc.py`:
  - `_stall_reading()`: with no owed record that reads, it also tries the busy lock and gives
    `halted` (a stop or a park recorded) and `last_step` (`run_records.read_step()`).
  - `stalled_of()`: stays pure. With no owed record it takes `last_step`'s step, else `build`, and
    `touched_ago` for how long it has sat.
  - `_stalled_changes()` (`--json`): adds `touched_ago` (`last_touched()`) for a factory change at
    `build` with no record, and only then.
  - `_train_text()`, shared by `_train_order()` and the new `train_of()`, which adds the run lock
    (`train_run_held()`) and each live change's own step (`read_land_step()`), its checkout found
    by `_change_trees()`; `_train_lines()` words it.
  - `_status_entries()`: `git status` runs with no optional lock, so a reading never rewrites the
    index (found by R8's test).
  - `print_status()`: `■ Factory: enabled` after the first line, `■ Train: <n>` after the board's
    states. `cli_status()` fills both, and `--json` gains `train`.
- `scripts/board.py`: nothing. It already puts `touched_ago` on each card before `stalled_of()`,
  and takes every field `_stall_reading()` gives.
- `skills/status/SKILL.md`: description, Step 1 (the factory line, the Train section, a patch
  round's wait), Step 3 rewritten. `skills/status/factory.md` (new): the factory's judgment.
- `plugins/factory/prompts/orienting.md`: *The update* points at status's report.
- Docs: `plugins/factory/README.md` (*What sdlc reads and writes of the factory's*, the owed
  record's lines, *The supervisor keeps you oriented*), `docs/REFERENCE.md`, `docs/FEATURES.md`,
  `README.md`, `AGENTS.md` (*The factory*).
- Tests: `tests/test_status.py`, `tests/test_stalled.py`, `tests/test_train_lifecycle.py`, and
  `tests/test_modules.py` (the README's names), and `tests/test_stage_lifecycle.py`, whose factory
  fixture gains an owed record: without one, on the board's fixed clock, it is now stalled. `checks.md` (new) for the prose.

Reused: `factory_enabled()`, `last_touched()`, `busy_held()`, `_ticket_alive()`, `idle_for()`,
`read_step()`, `read_land_step()`, `member_state()`, `LAND_STOPS`.

## Work order

1. **The factory line** (R1, R2): `cli_status()` and `print_status()`.
2. **A run with no owed record** (R3, R4, R8): `_stall_reading()`, `stalled_of()`,
   `_stalled_changes()`; the board follows.
3. **The train** (R5 to R8): `train_members()`, then `train_of()`, then the section and `--json`,
   with the lifecycle cells.
4. **The skill and its side file** (R9 to R16), with their `checks.md` sections.
5. **The orientation prompt and the docs** (R17, R18), with theirs.
6. The whole gate (R19).

## Tests

- R1, R2: `test_status.py`, the settings files in the repo and an empty home.
- R3: `test_stalled.py`, the rule on plain readings, then a real run's folder with no `owed.md`:
  inside the minutes, its lock held, a stop, a park, autopilot's loop.
- R4: `test_stalled.py`, one repo read by `status`, `--json` and the board.
- R5, R6: `test_status.py`, a train of a landed, a put-back, a waiting, a stopped and a gated
  change, the loop's lock free and held; no train; a garbled one.
- R7: `test_train_lifecycle.py`, a table of texts read by both, and the readers' cells.
- R8: `test_stalled.py` and `test_status.py`, both trees before and after, with every child
  process `status` starts recorded.
- R9 to R13, R15 to R18: `checks.md`, since only a revert of the prose could fail them, beside the
  suite tests the spec names.
- R14: `test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate`, and `checks.md`.
- R19: the gate.

## Rollback

`git revert <sha>` undoes it all: nothing is written outside the repo, and no record's format
changes. `status --json` loses `train`, which nothing reads yet.
