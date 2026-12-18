---
id: 435
slug: flag-a-factory-change-idle-at-a-supervisor-step
kind: plan
created: 2026-12-18
updated: 2026-12-18
---

# 435 — Flag a factory change left idle at a supervisor step · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/factory.py`: the new names (`OWED`, `OWED_RE`s, `BUSY_NAME`,
  `BUSY_GLOB`, `STALL_MINUTES`, `BUSY_STEPS`, `OWED_WRITERS`); `_busy()` (a context manager
  written like `landing.run_lock()`, on `_slot_dir()`, `_try_lock()`, `_unlock()`,
  `_ticket_alive()`); `owed_by()`, `owed_text()`, `read_owed()`, `_record_owed()` (on
  `run_state.loop_state()`, `find_change()`, `frontmatter()`, `read_stop`'s `STOPPED_RE`);
  `run_command()`, which `main()` calls in place of `COMMANDS[cmd].run`, taking the busy lock
  for `agent`, `gate`, `check` and `precheck` and writing the owed record in a `finally` for
  every writer R2 names; and `cmd_sweep()` with its `@command`, listed in `HELP_ORDER` after
  `ready`. The hook sits in the dispatch, not in each `cmd_*`, so a test calling a `cmd_*`
  in-process (most of the suite) writes no new record, and every real process (the supervisor's,
  the train's and autopilot's children) does.
- `scripts/factory_records.py`: pinned copies `OWED`, `OWED_NEXT_RE`/`OWED_*` regexes,
  `BUSY_NAME`, `BUSY_GLOB`, `STALL_MINUTES`, and `read_owed()` (text → fields), plus
  `owed(folder)` reading the file.
- `scripts/sdlc.py`: `busy_held(home, change)` beside `train_run_held()`, on `_ticket_alive()`;
  `stalled_of(rec)` beside `needs_of()`; `column()` gains `stalled` after Needs you; `status`
  reads `owed`, `live` and `autopilot_held` per open change at `build` (`_stall_reading()`,
  shared by the text and `--json` paths), prints a `■ Stalled` section (only when it holds a
  change) and `--json` gains `changes`, each open change with its `stalled`.
- `scripts/board.py`: `_entry()` fills the same fields and `stalled`; `autopilot_held` tried once a
  state read.
- `scripts/board.html`: `COLUMNS` gains `{ key: "stalled", label: "Stalled" }`; a card with
  `stalled` shows its step, since when and the command, by `textContent`.
- `plugins/factory/skills/build/SKILL.md`, `plugins/factory/skills/land/SKILL.md`: the sweep line
  and a `Bash(...)` rule each.
- `docs/REFERENCE.md`, `plugins/factory/README.md`, `docs/FEATURES.md`, `AGENTS.md`: R14.
- `skills/status/SKILL.md`: its `■ Needs you` line called it "the board's sixth state", false
  once Stalled is a column; it names `■ Stalled` now (found while building).
- `tests/test_board.py`, `tests/test_skills.py`: the pins of the columns, of a status record's
  keys and of the land skill's rules each gain the new item.
- `tests/test_factory_sweep.py` (new): R1–R8, R15.
- `tests/test_stalled.py` (new): R7's core half, R9–R12.
- `.sdlc/work/435-…/checks.md` (new): *Skills read the sweep*, *Docs name the stalled reading*.

## Work order

1. **The busy lock** (R1, R15): `BUSY_*`, `_busy()`, `run_command()` taking it for the four
   steps. Test: a blocking stand-in `claude` under a real `factory.py agent` process; the
   portable roundtrip.
2. **The owed record** (R2, R3, R4): `owed_by()`, `owed_text()`, `read_owed()`,
   `_record_owed()`, wired into `run_command()`'s `finally`. Tests: every writer leaves a record
   matching `verdicts`; `owed_by()` over `STEPS`; the loop never names `OWED`.
3. **`factory.py sweep`** (R5–R8): the read-only command. Tests: idle at `gate`, live never
   stalled, READY at `handback`, writes nothing.
4. **Core's reading** (R9–R12, R7's core half): pinned copies, `busy_held()`, `stalled_of()`,
   `column()`, `status` text and `--json`, the board's entry and page. Tests in
   `tests/test_stalled.py`.
5. **The skills** (R13) and **the docs** (R14), with `checks.md`.

## Tests

- R1: `test_factory_sweep.py::test_a_running_step_holds_its_busy_lock`.
- R2: `::test_each_writer_leaves_the_owed_record`, parametrized over the eleven writers, run
  through `run_command()` with parsed args (each refused, which still writes), compared with a
  fresh `verdicts`.
- R3: `::test_owed_by_covers_every_step`.
- R4: `::test_the_loop_never_reads_owed`: `run_state.py` names no `OWED`, and no function reachable
  by name from `cmd_verdicts` or `cmd_agent` (an AST call graph over the factory's scripts) does.
- R5: `::test_sweep_lists_a_change_idle_at_gate`. R6: `::test_sweep_never_flags_a_live_session`.
  R7: `::test_sweep_lists_a_ready_change_at_handback`. R8: `::test_sweep_writes_nothing`.
- R9: `test_stalled.py::test_stalled_of_*`, and `test_modules.py`'s existing
  `test_every_shared_name_is_the_factorys` plus a new pin of `read_owed()` against the factory's.
- R10: `::test_autopilot_changes_are_not_stalled_while_its_loop_runs`.
- R11: `::test_column_puts_a_stalled_change_in_stalled`, `::test_status_prints_a_stalled_section`,
  `::test_status_json_has_stalled`, `::test_board_state_carries_stalled`.
- R12: `::test_status_reading_writes_nothing`.
- R13: `tests/test_skills.py`, and `checks.md`'s *Skills read the sweep*.
- R14: `tests/test_feature_map.py`, and `checks.md`'s *Docs name the stalled reading*.
- R15: `tests/test_windows.py`, `::test_busy_lock_roundtrip` (portable).

## Rollback

`git revert` undoes all of it. What it leaves behind: `runs/owed.md` in the folders of changes
built while it was in, committed with them, which nothing reads after a revert; and, only from a
process killed outright, a dead `sdlc-factory-busy-*.lock` in the git common dir, which nothing
reads after a revert either and `rm "$(git rev-parse --git-common-dir)"/sdlc-factory-busy-*.lock`
removes.
