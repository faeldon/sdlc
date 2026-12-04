VERDICT: PASS

The change does what the intent says: a child `factory.py gate` started under the suite's setup skips the memory reading, and the train test leaves nothing running. I ran only the named tests below and did not re-run the suite.

## Notes
- `checks.md` does not exist (Tier 1), so there are no acceptance checks to read.
- The intent names no command a person runs, so I ran the closest path its own tests exercise:
  - `test_a_child_gate_never_reads_memory_in_the_suite` and `test_the_variable_turns_the_reading_off` passed.
  - `test_the_memory_copies_are_the_factorys` passed, so the two copies of `memory_pressure()` match.
  - `test_a_train_run_killed_at_its_gate_resumes` passed. Afterwards, `pgrep` found no `gate.py` or `train --run` process still running.
- `SDLC_NO_MEMORY_READING=1` is checked inside the `try` in both copies of `memory_pressure()`, so it still never raises. A host that never sets the variable keeps the real memory wait.
- `conftest.py` sets the variable for every test except those marked `real_memory`, and removes it for those.
- The `try`/`finally` cleanup in `_killed_at_its_gate` covers the Windows twin too, since it uses the same helper.
- I could not check the intent's claim that `./check.sh` passes under real memory pressure, because the machine's pressure level can't be forced from here. The gate record shows a green run.
- The two open questions in the intent (the variable's name and docs home, and cleanup for other tests) are answered by the build. The variable is `SDLC_NO_MEMORY_READING`, documented in `CONTRIBUTING.md` only. Only the one leaking test got the `finally`.

## Evidence
$ head -8 .sdlc/work/239-subprocess-gates-skip-memory/build/round-1.gate.md
GATE: PASS
Verdict: PASS
Command: ./check.sh
Exit: 0
exit: 0

$ uv run --quiet --group dev pytest -q tests/test_factory_gate.py::test_a_child_gate_never_reads_memory_in_the_suite tests/test_factory_gate.py::test_the_variable_turns_the_reading_off tests/test_hand_gate.py::test_the_memory_copies_are_the_factorys tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes 2>&1 | tail -4; echo "exit: $?"
....                                                                     [100%]
4 passed in 15.74s
exit: 0

$ pgrep -fl "gate.py|train --run" | head; echo "exit: $?"
exit: 0
