I built the change: each heavy factory step now records what it used, in its change's `runs/machine-use.jsonl`. Close sums the rows into `Sdlc-Use` trailer lines, and the retrospective reports them by kind of step. The touched and affected test files pass (890 + 214 + 14 tests) and ruff is clean. My one run of the whole suite, through `factory.py check`, had 9 failures. I fixed all of them and reran those files by name, but I haven't rerun the whole suite; the gate will.

**Slices built**
1. **The use row (factory.py), R1–R8.**
   - `machine_slots()` measures the block around both of its `yield`s, in a `try/finally`, using two new helpers. The row is written on every way out of the block, including a failed or timed-out step.
   - `_children_usage()` reads `getrusage(RUSAGE_CHILDREN)`, importing `resource` inside the function. On macOS `ru_maxrss` is bytes, so it's converted to KiB. Any failure gives None, and then no row is written.
   - A landing's `--build` is now named `build`, and `retro.WAIT_STEPS` lists it after `gate`.
   - `MACHINE_USE` is added to `RESOLVE_RECORDS`.
2. **Core's reader (factory_records.py), R9–R10.** `MACHINE_USE` (its name pinned in `tests/test_modules.py`), `machine_use(text)` and `use_by_step(rows)`.
3. **Close, R11–R12.** `metrics.use_trailers()`, plus `USE_STEPS`, a copy of `retro.WAIT_STEPS` that a test keeps in step. `parse_trailers()` reads the lines back as `use`. `closing._use_lines()` adds ` use=failed` to `Sdlc-Coverage` if building the lines fails.
4. **Retrospective, R13.** `pipeline_counts()` gains `machine_use`, and `retro._machine_use()` gives `pipeline.use`. Each change's own figures sit in `changes`, which only `--metrics` prints. The report gets a short table by step.
5. **Docs, R14.** REFERENCE.md (the pipeline's record list, `use`, and *Metrics*' `Sdlc-Use`), the factory README, and a `Sdlc-Use` entry in `docs/FEATURES.md`, which `test_feature_map` requires.

**Tests added**
- `tests/test_machine.py`:
  - `test_each_step_kind_writes_one_use_row` runs all 7 step kinds on commands that burn CPU, and fails on no row, two rows, or a `cpu` or `wall` of 0 (R1).
  - `test_a_check_inside_an_agent_names_what_its_caller_held` (R1).
  - `test_use_row_reads_rusage_across_the_block` covers both platforms' units and the null peak (R2).
  - `test_a_failed_or_timed_out_step_is_measured` (R3).
  - `test_a_wait_that_runs_out_writes_no_use_row` (R4).
  - `test_no_accounting_writes_no_row_and_the_step_runs`, marked `portable` (R5).
  - `test_measuring_never_changes_a_step` (R6).
  - `test_a_landing_build_is_its_own_step` (R7).
  - `test_resolve_records_hold_machine_use` (R8).
  - `test_a_use_row_never_makes_a_runs_folder` (D1).
- `tests/test_metrics.py`:
  - `test_machine_use_reads_every_row_shape` (R9).
  - `test_use_by_step_sums_each_step_apart` (R10).
  - `test_use_trailers_round_trip` and `test_use_trailer_leaves_unknown_peak_out` (R11).
  - `test_close_writes_use_lines_or_says_it_failed`, run on a real git branch with the clock frozen (R12).
  - `test_docs_name_the_use_record` (R14).
- `tests/test_retro.py`: `test_pipeline_use_per_step` and `test_use_quotients_are_null_with_nothing_to_divide` (R13).

I saw each new test fail before its code was written: on the missing `MACHINE_USE`, `machine_use`, `use_trailers` and `use`, and on the docs.

**What the full run caught, and what I did**
- **A change built by hand.** Core reads a change folder's `runs/` as the mark of a factory run: the hand gate refuses, and the board and `status` call it "factory". Writing the row would have created `runs/` on a hand-built change after one `factory.py check`. It also broke 155 R5 and 222 R14, which pin that `check` leaves a hand change's folder as it was. So a row is only appended into a `runs/` folder that already exists (D1 below).
- **`measure_change` was already at exactly the 100-line cap.** `_use_lines()` now reads the intent's stage itself, so the call fits on the existing `tail` line.
- **My R5 test read `factory.py`'s source.** That widened the test selection for a docstring edit past its cap, so I removed that check; the existing Windows test already covers a top-level `import resource`.

**plan.md:** written first. It now records these departures (D1, `_use_lines`' signature, FEATURES.md) and the extra tests.

**notes.md:** two open items. The 359 wait rows can still create `runs/` on a hand change whose `check` waited; D1's rule could apply to them too. And `factory_records.machine_use()` shares its name with `sdlc.py`'s board-strip `machine_use()`; the spec named it, so I kept it.

- DECISION: [default] Write a use row only into a `runs/` folder the change already has, never creating one, so a `factory.py check` on a change built by hand writes nothing. Going ahead with this unless told otherwise.
  - OPTION: only into an existing `runs/` — keeps 155 R5 and 222 R14 and core's factory mark; a `check` on a hand change goes unmeasured
  - OPTION: always create `runs/` — every `check` is measured; a hand change then reads as a factory run, and the hand gate refuses it
  - OPTION: change core to mark a factory run by `decision.md` instead — measures everything; touches the hand gate, the board and `status`, which is out of this change's scope
  - WHY: R1 measures the factory's steps, and every factory step already has `runs/` by then; creating it would break the hand path that 155 R5 pins
- UNTESTABLE: none
- PERSON: the spec's Verification: run a real factory build and landing on macOS or Linux, then check that the change's `runs/machine-use.jsonl` has plausible rows, its `Close` commit carries `Sdlc-Use` lines, and `/sdlc:retro` shows `pipeline.use`. This is a paid run, so it's the maintainer's.

## Evidence

$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev pytest -q -n 1 tests/test_machine.py tests/test_metrics.py tests/test_retro.py tests/test_modules.py tests/test_feature_map.py
$ uv run --group dev pytest -q -n 1 tests/test_hand_gate.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_round_tests.py::test_a_docstring_edit_on_this_repo_is_bounded
$ uv run --group dev pytest -q -n 1 tests/test_archive.py -k "measure or lead or machine or coverage or trailer"
