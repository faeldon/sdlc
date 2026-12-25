---
id: 564
slug: bisect-by-failing-tests
kind: plan
created: 2026-12-25
updated: 2026-12-25
---

# 564 — A red train tip is bisected by the tests that failed there · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/sdlc.py`: `CONFIG_KEYS["commands"]["bisect_check"] = None`, beside `land_rest` (R1).
- `scripts/run_records.py`: `SCOPE_RE` reads `bisect` too (R6).
- `scripts/retro.py`: `_gated()` leaves `bisect` attempts out of `check`'s median (R10).
- `plugins/factory/scripts/factory.py`: `BISECT_ENV` beside `ROUND_ENV`, stripped by
  `child_env()` (R5); `read_gate_file()` reads `Bisects:` into `bisects` (R6); `_gate_step()`
  asks `train.bisect_for()` after `land_rest_for()` and runs the command with `Scope: bisect` and
  `Bisects:` (R3); `cmd_gate()`'s docstring.
- `plugins/factory/scripts/train.py`: `covers(g)`, `_tip_red(state)`, `bisect_for(tree, state,
  name)` beside `land_rest_for()`; `_read_gates()` copies `bisects`; `_named_gate()` filters bisect
  verdicts (R7) and names `by bisect_check` (R8); `_train_gate()` names `bisect` in its step (R3);
  `train_record()`'s `TIP GATE:` by `covers()` (R9); module docstring (R15).
- `plugins/factory/scripts/landing.py`: `_land_gate_state()`'s train cover and own-record fallback
  and `gate_kind()` by `factory.train.covers` (R9).
- `tests/failed_gate.py` (new): the reader of a red gate record's failed test ids, stdlib only;
  run as a script by `check.sh --failed`, imported by `conftest.py` (R11, R12).
- `check.sh`: `--failed` (R11, R13).
- `tests/conftest.py`: `--failed` option, the filter, exit 5 under `--failed` alone (R12).
- `.sdlc/config.toml`: `bisect_check = "./check.sh --failed"` with its comment (R14).
- Docs (R15): `docs/REFERENCE.md` (*Configuration*'s toml block and the three-commands paragraph),
  `plugins/factory/README.md` (train paragraph), `plugins/factory/skills/land/SKILL.md` (`gate`
  bullet), `.sdlc/SDLC.md` (*The gate and the slow gate*), `docs/CONTRIBUTING.md` (`check.sh`'s
  modes), `train.py`'s docstring.
- Tests: `tests/test_config_resolution.py` (R1, beside `round_check`'s and `land_rest`'s key tests,
  where the repo keeps them, not `test_sdlc.py`), `tests/test_factory_gate.py` (R5, beside
  `ROUND_ENV`'s stripping), `tests/test_train.py` (R2–R4, R7–R9), `tests/test_land.py` (R9),
  `tests/test_retro.py` (R10), `tests/test_round_gate.py` (R11–R13), `tests/test_failed_gate.py`
  (new, portable, the reader's cases, R11).
- `.sdlc/work/564-bisect-by-failing-tests/checks.md` (new): *bisect_check is set* (R14), *docs
  name bisect_check* (R15).
- Found while building: `tests/test_modules.py` (`bisect_for` and `covers` are named train
  entries, as `land_rest_for` is), `tests/test_train_lifecycle.py` (`_tip_red` and `bisect_for`
  listed among the train's `SCHEDULES`), `tests/test_land.py`'s accept test (`read_gate_file()`'s
  new `bisects` key), `.sdlc/setup.json` (`sdlc.py record`: the new key is drift until recorded),
  REFERENCE.md's retro `seconds` passage, and `_land_gate_state()`'s own-record fallback, which
  skips bisect attempts too (R9). The land skill's bullet replaces the old ⌈log₂ n⌉ sentence at
  about its length, so the skill stays under its byte budget.

Reused, not re-derived: `_base_command()` (the base branch's key), `land_rest_for()`'s shape,
`_run_check()` with `extra`, `factory.work_rel()`, `train_live()`, the existing `drive_train`,
`_three()`, `_repo()`, `_commit()`, `_closes()`, `_gate_field()` helpers in `test_train.py`, and
`_scratch_run()` in `test_round_gate.py`.

## Work order

1. **The reader and `check.sh --failed`** (R11–R13): `tests/failed_gate.py` with its portable
   tests; `conftest.py`'s `--failed`; `check.sh`'s branch and usage line; the stand-in tests in
   `test_round_gate.py` (the stand-in `uv` runs the reader for real when asked to). Stands alone:
   nothing in the factory calls it yet.
2. **The key and the record's shape** (R1, R5, R6): `CONFIG_KEYS`, `SCOPE_RE`, `BISECT_ENV` in
   `child_env()`, `Bisects:` in `read_gate_file()`, copied by `_read_gates()`.
3. **Running a bisect gate** (R2, R3, R4): `bisect_for()`/`_tip_red()`, `_train_gate()`'s `bisect`,
   `_gate_step()`'s scope and lines. End to end through `drive_train` with a stand-in command
   that writes its env.
4. **Reading its verdicts** (R7, R8, R9): `covers()`, the filter in `_named_gate()`, the reason,
   the three readers. Unit tests on constructed states, plus the end-to-end train from step 3
   asserting the ejection's reason and the tip gated by `check`.
5. **Retro** (R10).
6. **Config and docs** (R14, R15) and `checks.md`.

## Tests

- R1: `test_bisect_check_is_a_commands_key` (`test_config_resolution.py`).
- R2: `test_bisect_check_is_read_from_the_base_branch_alone` (`test_train.py`): key set only in the
  change's checkout; no prefix runs it.
- R3, R8, R4 (tip by `check`): `test_a_red_tip_is_bisected_by_bisect_check` (`test_train.py`): three
  changes, `check` red while `bb.txt` exists, `bisect_check` a stand-in that writes its env and runs
  the same test; asserts the variables, `Scope: bisect` and a relative `Bisects:` line, the
  ejection's reason names `bisect_check`, and the new tip's gate has no `Scope:` line.
- R4: `test_without_bisect_check_every_prefix_runs_check` (unit, `_train_gate()`'s step has no
  `bisect`) and `test_bisect_for_names_the_tip_red_only_when_every_condition_holds` (None unset,
  at the tip, with a green tip, and with the record gone).
- R5: `test_no_other_command_sees_the_red_gate` (`test_factory_gate.py`).
- R6: `test_a_bisect_attempt_reads_as_bisect` (`test_factory_gate.py`, `read_gate_file()` and
  `run_records.read_gate_attempts()`).
- R7 (a), (b): `test_a_bisect_pass_at_the_new_tip_never_settles_it`,
  `test_a_bisect_pass_bound_to_an_old_red_is_bisected_again` (unit, `_train_gate()`).
- R8 (unit): `test_a_bisect_red_next_to_a_green_ejects_the_change_at_fault`.
- R9: `test_a_bisect_pass_is_no_tip_gate_line` (`train_record()`), and in `test_land.py`
  `test_a_bisect_pass_never_covers_a_change_at_its_gate` (`_land_gate_state()`) and
  `test_a_bisect_pass_gives_no_gate_kind` (`gate_kind()`).
- R10: `test_gated_leaves_bisect_attempts_out_of_checks_median` (`test_retro.py`).
- R11: `test_failed_gate.py` (portable): each case names or refuses; `test_round_gate.py`:
  `test_check_failed_runs_pytest_alone_on_a_nameable_record`,
  `test_check_failed_runs_every_step_otherwise`.
- R12: `test_round_gate.py`: `test_failed_collects_only_the_ids_the_record_names`,
  `test_failed_with_none_of_its_ids_here_passes`, `test_failed_with_round_or_rest_is_a_usage_error`.
  A record that names no ids under `--failed` deselects nothing (the whole suite runs, exit 5 kept).
- R13: `test_check_refuses_an_unknown_argument` extended (parametrized).
- R14, R15: `checks.md` sections.

## Rollback

`git revert` undoes all of it: a key, a scope, a reader and docs. Nothing is written outside the
repo. A gate record already holding a `Scope: bisect` attempt reads, after a revert, as `full`
(the old `SCOPE_RE`): a train in flight at the revert should be stopped (`train --stop`) and
landed again, so no reverted reader takes a bisect pass as a tip's.
