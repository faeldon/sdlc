Requirements R1–R16 are built and their tests pass, and the full gate is green. The work is uncommitted on the change's branch and HEAD hasn't moved. One call the spec left open is raised below as a `[default]` decision.

## Slices built

1. **Measuring** (R1–R3, R15):
   - `measured_cores()` takes the 90th percentile by nearest rank of a step's last 20 runs, and counts only from 5 runs.
   - `fit_weight()` is never below 1 and never above the fixed weight.
   - `cpu_of()` and `cpu_reading()` give the load average and, on Linux, a CPU-pressure veto. They run no subprocess and return None where there is no reading.
   - The suite turns the CPU reading off with `SDLC_NO_CPU_READING=1`, set in `tests/conftest.py`; a test marked `real_cpu` reads the machine. The marker is declared in `pyproject.toml`.
2. **History** (R4): `_use_end()` now appends `{step, level, cores, at}` to `sdlc-factory-machine-history.jsonl` in the git common dir, with or without a change record.
   - Past 256 KiB the file is rewritten atomically, keeping the last 20 rows of each step and level.
   - A failed write is dropped, and the change's own `runs/` row is written as before.
3. **Holds** (R12): every hold now carries `admitted` and `cores`, and each use row carries `admitted`. `factory.py` gains `read_hold()`, and `factory_records.py` holds the same source.
4. **Admission** (R5–R11), in `machine_slots()`:
   - The mode is decided once, on entry. In `fit` mode the ticket and slots use the fit weight, and the cores check sits right after the memory check, through `_cpu_busy()` and `_read_cpu()`.
   - A step that doesn't fit writes `cpu` into its ticket, prints its waiting line once, and polls every `CPU_POLL` on the same `SLOT_WAIT` clock. Past the limit it raises `SlotWaitExpired`, and its wait row counts those seconds under `pool`.
   - A step alone in the pool never waits on cores. A reading that fails mid-wait rewrites the ticket to the fixed weight, for good.
   - `SDLC_CPUS` stays the fixed weight's share.
5. **Core** (R13, R14):
   - `machine_use()` gains `by_admission`.
   - While any hold is live, `status` prints `■ Machine: … ; by measured fit n, by fixed weight n`.
   - The board shows the same split, and `CAUSE_WORDS` gains `cpu: "cores busy"` in both copies.
   - The hand gate is unchanged.
6. **Docs** (R16): the factory README (*One machine budget*, *The gate queue*), REFERENCE.md (*The machine's share*), AGENTS.md's factory paragraph, and both docstrings.

## Tests added and what they prove

- **R1–R12** (`tests/test_machine.py`): each test the spec names, covering the percentile, the cap, the readings, the history file, the fallback, and how a step waits or starts.
- **R13** (`tests/test_gate_queue.py`): the `status` line, the board's split, and the board's cause words matching `status`'s.
- **R14** (`tests/test_hand_gate.py`): `test_the_hand_gate_admits_by_fixed_weight_alone`. It pins behaviour that didn't change, so it passed from the start.
- **R12 pin** (`tests/test_modules.py`): `read_hold` and `_whole` have the same source in both scripts, and `ADMISSIONS` is now among the shared constants.

**Red first.** Slices 1 and 2 and the R13 tests failed before their code existed, for the reason expected. The R5–R11 tests were written after the code in their slice. To show they can fail, I temporarily removed the cores check: the R6, R9 and R11 tests went red, and I restored the file.

**One existing test edited.** `test_board.py::test_the_band_shows_the_slots_in_use_by_kind` compares the whole `machine_use()` dict, so it now names `by_admission`.

**R16 is proved by `checks.md`, not the suite.** The spec names a suite test, `test_the_docs_name_admission_by_fit`. Only a deliberate revert could break the docs' wording, so its four sections are in `checks.md`, as the process doc's *Acceptance* asks. All four pass through `sdlc.py accept`.

## Runs

- 32 of this change's tests in `test_machine.py` passed (226 deselected).
- 5 in `test_gate_queue.py` passed.
- 4 named tests in `test_hand_gate.py`, `test_modules.py` and `test_board.py` passed.
- `ruff check` and `ruff format --check` are clean.
- `test_machine.py` and `test_gate_queue.py` as whole files passed with 290 tests after slice 2. They were not rerun as whole files after slices 3–5, but the full `factory.py check 366` covers them.
- The full `factory.py check 366` exited 0, including `claude plugin validate --strict`. I ran it through `| tail`, so it isn't cited below; the gate reruns it anyway.

## plan.md and notes.md

- **plan.md:** written first, and now also names the helpers the wait needed: `_read_cpu`, `_cpu_busy`, `_note_ticket` and `ADMISSIONS`.
- **notes.md:** records why a check inside an agent's session ignores its own change's holds, why R16 went to `checks.md`, and the one existing test edited. It holds no open items.

- DECISION: [default] A check run inside an agent's session (`held > 0`) leaves its own change's holds out of the cores check: out of "is any other hold live" and out of the declared-cores sum. Going ahead with this unless told otherwise.
  - OPTION: leave own change's holds out — the nested check can't wait on CPU behind the session that is waiting on it; the load average still counts that session
  - OPTION: count every live hold, as R7 reads literally — a nested check can wait until `SLOT_WAIT` runs out behind its own parent session
  - WHY: R7 promises every CPU wait ends when the holds it waits behind end, and a nested check's parent hold can't end before the check does

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_machine.py -k "measured_cores or too_little or fit_weight or cpu_of or cpu_reading or reads_no_cpu or machine_history or history_trim or history_that or admits_by_fixed or cores_fit or cores_dont or lone_step or mid_wait or queue_order or past_its_limit or fixed_share or how_it_was"
$ uv run --group dev pytest -q tests/test_gate_queue.py -k "by_admission or how_each_held or no_machine_line or cpu_wait or cause_words"
$ uv run --group dev pytest -q tests/test_hand_gate.py::test_the_hand_gate_admits_by_fixed_weight_alone tests/test_modules.py::test_the_machine_records_names_stay_pinned tests/test_modules.py::test_every_shared_name_is_the_factorys tests/test_board.py::test_the_band_shows_the_slots_in_use_by_kind
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 366
