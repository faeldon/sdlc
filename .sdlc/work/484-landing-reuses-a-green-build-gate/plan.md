---
id: 484
slug: landing-reuses-a-green-build-gate
kind: plan
created: 2026-12-20
updated: 2026-12-20
---

# 484 — A landing reuses a change's green build gate when the base moved by the register alone · plan

> Written after reading `factory.py`'s `_gate_step()`, `read_gate_file()`, `worktree_tree()` and
> `_round_command()`; `landing.py`'s `_train_gate()`, `_train_build()`, `_reusable_build()`,
> `_reuse_build()`, `_read_gates()`, `train_record()`, `_run_steps()`, `_run_end()`,
> `_land_close_step()`, `_relanded_by_person()` and `land_question()`; core's
> `factory_records.read_gate_attempts()` and `pipeline_counts()`, and `retro._pipeline()`.

## Files to change

- `plugins/factory/scripts/factory.py`: `SCOPE_RE` reads `round|land_rest`. `_gate_step()` takes
  `worktree_tree()` inside the slot for a round or patch attempt (`Worktree:`), and the sha256 of
  `SDLC_CHANGED` for a round-scope one (`Changed:`). With `--land` in a train it asks
  `landing.land_rest_for()` and runs `land_rest` (`Scope: land_rest`, `Reused:`). `read_gate_file()`
  returns `worktree`, `changed` and `reused`.
- `plugins/factory/scripts/landing.py`:
  - `reusable_gate()` (new), the one decision (R2). `_round_sources()` (new) lists the vouched
    round and patch gate files newest first.
  - `land_rest_for()` (new): the `land_rest` command and env when the digest matches (R4).
  - `_reuse_gate()` (new): the reused PASS, shaped like `_reuse_build()` (R3).
  - `_train_gate()`: tries the reuse before naming a `gate`, and adds `rest` to a gate it names.
  - `_read_gates()`: keeps `scope`/`reused`/`command` on each gate entry and notes
    `gate_reused` once.
  - `_train_reading()`: pops `gate_reused` into the reading.
  - `_run_steps()` / `_run_end()`: print the reuse and list `gates_reused`.
  - `train_record()`: adds the `REUSED GATE:` line.
  - `_landed_gate()` (new, R11), called in `_land_close_step()` after `_relanded_by_person()`.
  - `REUSE_SAID` (new) in `land_question()` (R9).
- `scripts/factory_records.py`: `SCOPE_RE` copy. `pipeline_counts()` gains `train_size`, and
  each gate gains `exit`.
- `scripts/retro.py`: `_pipeline()`'s `landing.gated`, and one line in `_pipeline_speed_text()`.
  `land_gates` counts only attempts that ran.
- `scripts/metrics.py`: the docstring's `gate=` field (R11). `parse_trailers()` is unchanged.
- `scripts/sdlc.py`: `CONFIG_KEYS["commands"]["land_rest"] = None` (R7).
- `check.sh`, `tests/conftest.py`, `tests/round_gate.py`: `--rest` (R8). `.sdlc/config.toml`:
  `land_rest`, and the `round_check` comment.
- Docs (R13): `plugins/factory/README.md`, `docs/REFERENCE.md`, `plugins/factory/skills/land/SKILL.md`,
  `AGENTS.md`, `docs/CONTRIBUTING.md`, `.sdlc/SDLC.md`.
- Tests: `tests/test_factory_gate.py` (R1), `tests/test_config_resolution.py` (R7),
  `tests/test_train.py` (R2–R6), `tests/test_land.py` (R9, R11, and `read_gate_file`'s shape),
  `tests/test_metrics.py` (R11), `tests/test_retro.py` (R10, R12), `tests/test_round_gate.py` (R8).
- `.sdlc/work/484-…/checks.md` (new): *The docs name the reused landing gate* (R13).

## Work order

1. **The round gate records its tree (R1, R10's readers).** `Worktree:`/`Changed:` lines, the
   readers' new keys, and both `SCOPE_RE`s. Test first in `test_factory_gate.py`.
2. **`land_rest` is a known key (R7).** `CONFIG_KEYS`, read through `_base_command()`.
3. **The full-scope reuse (R2, R3, R5, R6).** `reusable_gate()`, `_reuse_gate()`, `_train_gate()`,
   the reading's `gate_reused`, the loop's line and `gates_reused`, `REUSED GATE:`. Tests in
   `test_train.py`: the parametrized no-reuse cases on `reusable_gate()` directly, and one
   `drive_train` landing of a train of one past an `inbox-commit`.
4. **The round-scope reuse (R4).** `land_rest_for()`, used by `_gate_step(--land)` and by
   `_train_gate()`'s `rest`.
5. **`gate=` on the landed commit (R11).** `_landed_gate()`, and the metrics docstring.
6. **The retrospective's `gated` (R12).** `train_size`, `_pipeline()`, the report line.
7. **This repo's `--rest` (R8).** `check.sh`, `conftest.py`, `round_gate.py`, `config.toml`.
8. **The question (R9)**, then **the docs and `checks.md` (R13)**.

## Tests

- R1: `test_a_round_attempt_records_its_tree_and_changed_paths` (`test_factory_gate.py`): round,
  patch and `--land` attempts; the `Changed:` digest equals the sha256 of the paths told.
- R2: `test_reusable_gate_refuses` (`test_train.py`), parametrized: code move, resolved conflict,
  due build, unvouched, newest matching FAIL, changed command, pruned tree, no `Worktree:`. Also
  `test_reusable_gate_finds_a_register_only_move`.
- R3, R6: `test_a_train_of_one_reuses_its_round_gate` drives a train past an `inbox-commit`. It
  checks there is no `gate` step, the reused attempt is vouched, the reading's `gate_reused`, the
  `REUSED GATE:` line, `gate=reused`, and that the change closes. The loop's line and
  `gates_reused` are checked through `_run_loop()` with stand-in readings.
- R4: `test_a_round_scope_reuse_runs_land_rest` (set and digest equal → `land_rest`), and
  `test_a_round_scope_gate_runs_check_without_land_rest` (unset, or a different digest →
  `check`). A red `land_rest` ejects (`test_a_red_land_rest_ejects`).
- R5: `test_a_train_of_two_never_reuses_the_tips_round_gate`. The existing train tests stay
  unchanged.
- R7: `test_land_rest_is_a_commands_key` (`test_config_resolution.py`).
- R8: `test_rest_and_round_split_the_suite` and `test_rest_with_nothing_left_out_exits_0`
  (`test_round_gate.py`).
- R9: `test_the_question_names_the_reused_gate_when_gated` (`test_land.py`).
- R10: `test_a_reused_attempt_adds_no_seconds_and_land_rest_reads_its_scope` (`test_retro.py`).
- R11: `test_landed_gate_kinds` (`test_land.py`): each of the five kinds through `_landed_gate()`
  on a scratch commit, a `by=` rewrite keeping it, and a rerun not amending. Also
  `test_parse_trailers_reads_the_gate_field` (`test_metrics.py`).
- R12: `test_the_pipeline_counts_how_landings_were_gated` (`test_retro.py`).
- R13: `checks.md`.

## Departures from the plan, as built

- **`gate=` shares the records' amend.** The plan's `_landed_gate()` made its own message-only amend.
  That amend flushed git's memo, which put the driven train of three over `STEP_GIT_BOUND`
  (174 calls against 156; the base commit already sits at exactly 156). So `_landed_gate()` now
  hands the rewritten message to `_amend_record(message=…)`. Close makes that one amend anyway,
  and `_landed_gate()` takes its place in `_land_close_step()`. The amend is message-only
  (`--only`) when nothing is dirty. `gate_kind()` asks the base for its `check` only when no
  passing gate covers the change. The test's count is back to its old total.
- **`reusable_gate(state, name)`** reads each change's checkout from the train's state, so
  `_gate_step(--land)` and `_train_gate()` call it alike. `_matching_attempt()` holds the tree
  comparison and runs first; `build_due()` runs only once a matching PASS is found.
- **`Tree: unchanged`** is not parsed. A PASS is written only with the tree unchanged
  (`_gate_step()`), and a hand-edited record isn't vouched.
- **R11's five cases** are pinned end to end in `test_train.py`: `reused`, `rest`, `full`, and
  `train`/`full` in the train of three, and `none` with no check. `test_land.py` holds the unit
  tests of `gate_kind()` and `_landed_gate()`, the rerun, the `by=` rewrite and the kinds' pin to
  `metrics.LANDED_GATES`.
- **`land_gates`** in the retrospective is unchanged. `gated.seconds` counts only attempts that
  ran. `saved_s` is `{"estimate", "n"}`, where `n` is the reused and rest landings it is over.
- **`.sdlc/setup.json`** is recorded again: `drift` tracks `CONFIG_KEYS`, so a new `[commands]`
  key is owed a `record`, which the spec said it wasn't.
- **Other tests touched**: `test_patch_round.py` (R1's patch attempt), `test_hand_gate.py`
  (`_masked()` leaves out `Worktree:`, which the hand gate never writes), and `test_modules.py`
  (the reader pin compares the shared keys).
- **The question's words** say "round gate", not "build gate": `test_the_landing_question_names_only_what_the_batch_holds` pins
  "build" to the slow gate's clause.

- **An untracked path is never reused (D: default, raised in the report).** The full suite showed
  217 R2's test, `test_a_train_of_one_whose_commit_fails_the_check_is_ejected`, landing a change
  its committed form fails. Its check reads `git ls-files`: the round's new file was untracked as
  the round ran, the tree is the same, and the check's answer isn't. A round attempt now records
  `Untracked: <n>`, the paths outside the change folders and the id counter that were untracked
  as it ran (`factory._unseen_paths()`), and `reusable_gate()` never reuses one with any. Without
  this, R5's existing train-of-one tests would not pass unchanged. A change that adds a new file
  is gated in full.

## Patch round 1: the leak scan at every landing (D6)

- **What.** `landing.leak_lines(root, folder)` runs `factory.forbidden_lines()` (the factory's
  copy of `tests/test_nothing_local.py`'s shapes, pinned to them, plus the main checkout's
  `.sdlc/terms.local` terms) over the change's folder and, in a train, over every live change
  stacked under it, each in its own worktree. `gate --land` (not `--build`) calls it before it
  looks for a reuse. On a hit it takes no slot and runs nothing: its attempt is `GATE: FAIL`,
  `Exit: leak`, its output naming each `<change>/<path>:<line>` (never the text) and
  `factory.py defuse`. `_train_gate()` reuses no full-scope gate while a hit is left, so the gate
  is named and is red. The red reads as any other, so the train bisects and ejects the change
  holding the leak.
- **Tests** (`tests/test_train.py`): `test_a_leak_in_the_folder_is_a_red_landing_gate` (a reused,
  a `land_rest` and a `check` landing, each red and ejected with nothing run) and
  `test_a_leak_under_the_tip_ejects_the_change_that_holds_it` (a leak in the first change of
  two reddens the tip; the bisection ejects it and the second lands).
- **Not covered.** A host whose base branch names no `[commands] check` has no landing gate, so
  nothing is scanned there; nor is text written after the gate and before close (the landing's own
  records go through `_placeholders()` as they are written).

## Rollback

`git revert` undoes the code. What it leaves behind:

- `Worktree:`/`Changed:` lines in committed gate records, which older readers skip.
- `gate=` fields on landed commits' `Sdlc-Landed` lines, which `parse_trailers()` reads as an
  extra field that no older reader uses.
- Records-ledger lines in the git common dir, which vouch for records only by their hash.

None needs undoing.
