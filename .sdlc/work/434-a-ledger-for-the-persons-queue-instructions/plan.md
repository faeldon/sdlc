---
id: 434
slug: a-ledger-for-the-persons-queue-instructions
kind: plan
created: 2026-12-18
updated: 2026-12-18
---

# 434 — A durable home for the person's instructions about the factory's queue · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/factory.py`: `SUPERVISOR_LEDGER`, `SUPERVISOR_LOCK`, `INSTRUCTION_FILE`
  (`.sdlc/reports/instruction.md`, spelled out: `REPORTS` is defined further down),
  `INSTRUCTION_UNTIL_RE` (not `UNTIL_RE`, which the park's `SDLC-BUSY-UNTIL:` already names),
  `POINT_RE`; the pure readers `read_instructions(text)`
  and `instruction_state(rows, closed_names, open_names=None)`; `open_instructions(root, base)`
  (the ledger read, closed names from `closes()`, open names from `holding._change_trees()`);
  `cmd_instruct()` with its three forms and the `instruct` `@command` beside `tell`, in
  `HELP_ORDER`; `_start_out()` and `cmd_seed_start()` add `instructions`. Reuses `cmd_tell()`'s
  shape, `_try_lock()`/`_unlock()`, `_record_write(append=True)`, `_slot_dir()`,
  `main_checkout()`, `_stamp_of(_clock())`, `holding.dep_states()`, `holding.held()`,
  `depends_ids()`, `R_LINE_RE`, `ENTRY_ID_RE`, `DEP_ID_RE`.
- `plugins/factory/scripts/landing.py`: `released_by()` adds `instructions` to each item and
  takes a `problems` list; `_land_close_step()` turns a problem into `released_problem`; R16's
  `_train_stop()` nit.
- `scripts/factory_records.py`: copies of `SUPERVISOR_LEDGER`, `read_instructions()`,
  `instruction_state()`.
- `scripts/sdlc.py`: `instructions(home, trunk, open_names)` (read-only), `status`'s
  *Your instructions* section and `status --json`'s `instructions`.
- `scripts/board.py`: `state()`'s `instructions`, and a band on the page built with `textContent`.
- `plugins/factory/skills/build/SKILL.md`: the reading sentence, *Words about the queue*, the
  `instruct` rule. `plugins/factory/skills/land/SKILL.md`: the reading sentence, `released`'s
  instructions, the rule.
- Docs: `docs/REFERENCE.md` (the git-common-dir files, *Status*, R17's sentence),
  `plugins/factory/README.md` (command table), `docs/FEATURES.md`, `docs/PROCESS.md`, `AGENTS.md`.
- Tests: `tests/test_supervisor.py` (new: R1–R7, R10–R12, R18), `tests/test_status.py` (new: R8),
  `tests/test_board.py` (R9), `tests/test_modules.py` (R13: names, record file, pin test),
  `tests/test_land.py` (R11's `land --close`, and `released`'s new field in the 303 test),
  `tests/test_skills.py` (the land skill's rules gain `instruct`), `tests/test_feature_map.py`
  (`instruct` on both maps).
- `.sdlc/work/434-…/checks.md` (new): R15's AGENTS.md line, R16, R17.

## Work order

1. The ledger's pure reading: `read_instructions()` and `instruction_state()` in `factory.py`,
   then their copies in `factory_records.py`, pinned in `test_modules.py` (R6's fold, R13).
2. `instruct` writing a line from the words file, with its refusals and the lock (R1–R4, R18).
3. `--close` and `--list` (R5–R7).
4. `start`'s and the seed start's `instructions` (R10, R12).
5. `released_by()`'s `instructions` and `land --close`'s note (R11).
6. Core: `sdlc.instructions()`, `status` and `status --json` (R8); the board (R9).
7. Skills (R14), docs and maps (R15), the two nits (R16, R17), `checks.md`.

## Tests

- R1, R2, R3, R4, R5, R7, R18: `tests/test_supervisor.py`, `instruct` run in-process on a scratch
  host (`test_holding.py`'s shape), asserting ledger bytes and the words file.
- R6: `test_supervisor.py`, a `Close` commit in the scratch repo turns the line `landed`; the
  file's bytes unchanged.
- R8: `tests/test_status.py`, `status` and `status --json` on a scratch host with a ledger.
- R9: `tests/test_board.py`, `state()`'s `instructions`.
- R10, R12: `test_supervisor.py`, `cmd_start` on a change named and not named; a held change with
  and without a line.
- R11: `test_supervisor.py`, `released_by()` on a hold released by a `Close` commit; `land
  --close` with no ledger and an unreadable one (`test_land.py`'s helpers).
- R13: `tests/test_modules.py`, the names in `RECORD_NAMES` and a pin comparing the two copies'
  output on the same rows.
- R14: `tests/test_skills.py` as it stands (rules, one WAIT); R15: `tests/test_feature_map.py`
  and the `checks.md` section; R16, R17: `checks.md`; R16 also `tests/test_train.py` as it
  stands.

## Rollback

`git revert` undoes the code. It doesn't remove `sdlc-factory-supervisor.jsonl` (and its
`.lock`) from the git common dir, written by any `instruct` run since: delete them by hand
(`rm "$(git rev-parse --git-common-dir)"/sdlc-factory-supervisor.*`). Nothing reads them once
reverted, so leaving them is harmless. A words file left in `.sdlc/reports/instruction.md` is
ignored by git.
