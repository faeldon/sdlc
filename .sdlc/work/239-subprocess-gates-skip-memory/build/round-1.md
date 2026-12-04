Tests now prove that gates started by the suite in child processes skip the memory reading. The changed tests pass, and so does a full run through a gate slot: 4202 passed, 29 skipped, with ruff and plugin validation clean. Nothing is committed.

**What changed, in four slices (`plan.md` written first):**
1. **The switch.** I added `NO_MEMORY_READING = "SDLC_NO_MEMORY_READING"` to `factory.py`. When it is set to `1`, `memory_pressure()` returns None before reading anything. The check sits inside the existing `try`, so the function still never raises. A real gate in a host never has the variable set, so it waits out memory pressure exactly as before.
2. **Child processes.** The `no_memory_reading` fixture in `tests/conftest.py` keeps its in-process patch and now also sets the variable, which every child a test starts inherits. A test marked `real_memory` gets neither, and the fixture removes the variable for it, so it still reads the machine.
3. **The hand gate.** `sdlc.py`'s copy got the same constant and the same function body.
4. **No leftover processes.** In `_killed_at_its_gate` (`tests/test_train.py`), the wait for the gate is now inside `try`/`finally`. The `finally` kills the `train --run` process tree, ignoring an `OSError`, waits for it, and touches the flag that releases the blocking check. Its Windows twin shares the helper, so it gets the same cleanup.

`docs/CONTRIBUTING.md` now names the variable as the test suite's own switch, not a host's. The code has a comment saying the same.

**Tests added:**
- `test_the_variable_turns_the_reading_off`: with a stand-in reading that says pressure, the factory's reading is True when the variable is unset or `0`, and None when it is `1`.
- `test_a_child_gate_never_reads_memory_in_the_suite`: starts `factory.py gate` as a child whose reading always says pressure. Without the variable, the child prints "waiting for memory", which shows the stand-in works. With the fixture's environment, it exits 0 and reports `waited == 0.0`. It also checks the fixture set the variable.
- `test_the_memory_copies_are_the_factorys`, extended: the constant now matches too, and the two `memory_pressure()` sources are compared as text, read from the files with `ast` because the fixture swaps the loaded function for a lambda. I broke `sdlc.py`'s copy on purpose and it failed, then restored it.
- `test_the_hand_gates_reading_follows_the_suites_switch`: `sdlc.py`'s copy returns None while the variable is set.

Both new factory tests failed first, for the reasons expected: the constant didn't exist yet, then the fixture didn't set the variable. I also forced the train test to fail by setting `STARTED_WITHIN = 0.01` for one run, then restored the file. Afterwards `pgrep -fl "factory.py train --run"` found nothing, so the cleanup holds when the assert fails.

`plan.md` changed from its first draft in two places: the fixture removing the variable for `real_memory` tests, and the extra hand-gate test. Nothing was left in `notes.md`.

- DECISION: [default] (Open question 1) Call the variable `SDLC_NO_MEMORY_READING` and document it only in `CONTRIBUTING.md`, as the suite's own switch, not in `REFERENCE.md` as one a host may set. Going ahead with that unless told otherwise.
  - OPTION: suite-only, in CONTRIBUTING.md: matches the constraint that a host never sets it by accident, and real gates are unchanged; a host's own CI can't use it as a supported switch
  - OPTION: a documented host switch in REFERENCE.md: a host's CI could skip memory waits; it becomes part of the host-facing contract, and turning it on by mistake disables 237's protection
  - WHY: the intent's constraint that only the suite's own gates skip the wait
- DECISION: [default] (Open question 2) Add the `finally` cleanup only to `_killed_at_its_gate` (shared by the POSIX and Windows tests). Going ahead unless told otherwise.
  - OPTION: only that helper: it is the only test that starts `train --run` as a background process; the others run the loop in-process or with `subprocess.run`, which always waits for the child
  - OPTION: every test that starts `train --run` or `autopilot --run`: more uniform, but wraps calls that can't leak
  - WHY: no other test in `tests/` starts `train --run` in the background (grep of `"--run"`)

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory_gate.py -k "variable_turns or child_gate_never"   (before the code)
FAILED tests/test_factory_gate.py::test_the_variable_turns_the_reading_off - ...
FAILED tests/test_factory_gate.py::test_a_child_gate_never_reads_memory_in_the_suite
2 failed, 83 deselected in 3.11s
exit: 1

$ uv run --group dev pytest -q tests/test_hand_gate.py -k "memory_copies or suites_switch"   (sdlc.py's copy broken on purpose, then restored)
2 failed, 68 deselected in 0.27s
exit: 1

$ uv run --group dev pytest -q tests/test_hand_gate.py -k "memory_copies or suites_switch"
2 passed, 68 deselected in 0.21s
exit: 0

$ uv run --quiet --group dev pytest -q tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes   (STARTED_WITHIN forced to 0.01, then restored)
FAILED tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes - Ass...
1 failed in 1.04s
exit: 1

$ pgrep -fl "factory.py train --run"; echo "pgrep exit: $?"
pgrep exit: 1
exit: 1

$ uv run --quiet --group dev pytest -q tests/test_factory_gate.py::test_the_variable_turns_the_reading_off tests/test_factory_gate.py::test_a_child_gate_never_reads_memory_in_the_suite tests/test_factory_gate.py::test_a_test_never_reads_this_machines_memory tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other tests/test_hand_gate.py::test_the_memory_copies_are_the_factorys tests/test_hand_gate.py::test_the_hand_gates_reading_follows_the_suites_switch tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses tests/test_modules.py
59 passed in 30.50s
exit: 0

$ uv run --quiet --group dev pytest -q tests/test_nothing_local.py tests/test_feature_map.py
18 passed in 0.72s
exit: 0

$ uv run --group dev ruff format --check .
346 files already formatted
exit: 0

$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 239 > /tmp/check239.log 2>&1; echo "exit: $?"
4202 passed, 29 skipped in 262.72s (0:04:22)
✔ Validation passed
exit: 0

$ uv run --quiet --group dev pytest -q tests/test_factory_gate.py::test_the_variable_turns_the_reading_off tests/test_factory_gate.py::test_a_child_gate_never_reads_memory_in_the_suite tests/test_hand_gate.py::test_the_memory_copies_are_the_factorys tests/test_hand_gate.py::test_the_hand_gates_reading_follows_the_suites_switch tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes > /tmp/named239.log 2>&1; echo "exit: $?"
5 passed in 13.85s
exit: 0

$ git status --short
 M docs/CONTRIBUTING.md
 M plugins/factory/scripts/factory.py
 M scripts/sdlc.py
 M tests/conftest.py
 M tests/test_factory_gate.py
 M tests/test_hand_gate.py
 M tests/test_train.py
?? .sdlc/work/239-subprocess-gates-skip-memory/
exit: 0
