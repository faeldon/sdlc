# Plan

> How 239 is built: the files it changes, the order of its slices, the test each owes and what a
> revert wouldn't undo. Written after reading the code; updated when the build departs from it.

## Files to change

- `plugins/factory/scripts/factory.py`: a constant `NO_MEMORY_READING = "SDLC_NO_MEMORY_READING"`
  beside `MEMORY_POLL`, and `memory_pressure()` returning None first thing when the environment
  sets it to `1`, inside its `try`, so it still never raises. `_short_of_memory()` and
  `gate_slot()` are untouched: a None reading already never waits.
- `scripts/sdlc.py`: the same constant and the same `memory_pressure()`, the copies kept
  identical.
- `tests/conftest.py`: `no_memory_reading` also `monkeypatch.setenv(NO_MEMORY_READING, "1")`,
  which every child process a test starts inherits; a `real_memory` test gets neither, and has
  the variable taken out (`delenv`) so it reads the machine whatever the outer environment says.
- `tests/test_train.py`: `_killed_at_its_gate()` wraps the wait for the gate and the kill in
  `try`/`finally`, so the loop's process tree is killed, waited for and its blocking check
  released (`flag.touch()`) even when an assert fails.
- `tests/test_factory_gate.py`: the child-gate test, and the in-process one for the variable.
- `tests/test_hand_gate.py`: the pin grows to the constant and to `memory_pressure()`'s source
  (read from each file by `ast`, since the fixture stands a lambda in for the loaded function).
- `docs/CONTRIBUTING.md`: the variable named where the suite's memory stand-in is described, as
  the suite's own switch, not a host's.

## Work order

1. **The switch, in-process.** Test: with the variable set and a stand-in `pressure_of()` that
   always says pressure, `factory.memory_pressure()` is None; unset, it is True. Then the code.
2. **A child gate skips memory.** Test: a child `factory.py gate`, started through a wrapper that
   stands in `pressure_of()` saying pressure and a short `SLOT_WAIT`, waits for memory with the
   variable unset (the stand-in works) and runs at once with the environment the fixture set.
   Then the fixture's `setenv`.
3. **The hand gate's copy.** Test: the pin compares the constant and `memory_pressure()`'s source
   in both files, and sdlc's reading is None under the variable. Then `sdlc.py`'s copy.
4. **No leak.** `_killed_at_its_gate()`'s `try`/`finally` (a test's own cleanup: shown by reading
   it and by the test still passing).
5. **Docs.** CONTRIBUTING.md.

## Tests

- `test_the_variable_turns_the_reading_off` (test_factory_gate.py): the switch in `factory.py`.
- `test_a_child_gate_never_reads_memory_in_the_suite` (test_factory_gate.py): Outcome 2, and
  through it Outcome 1's "a child process".
- `test_the_memory_copies_are_the_factorys` (test_hand_gate.py), extended: Outcome 4, the copies
  identical (the constant, and `memory_pressure()`'s source read by `ast`).
- `test_the_hand_gates_reading_follows_the_suites_switch` (test_hand_gate.py): Outcome 4's
  behaviour, sdlc's copy reading None under the variable.
- `test_a_train_run_killed_at_its_gate_resumes`: still passes with the cleanup (Outcome 3).

## Rollback

Nothing outside the tree: `git revert` undoes all of it.
