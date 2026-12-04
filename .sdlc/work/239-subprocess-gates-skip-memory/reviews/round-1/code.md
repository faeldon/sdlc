VERDICT: PASS

## Notes

- Correctness: each Outcome has code and a test.
  - The `memory_pressure()` copies return None first thing, inside the `try`, when the variable is `1`, so the function still never raises. A real gate with the variable unset reads memory exactly as 237 made it.
  - The conftest fixture sets the variable for child processes and clears it for `real_memory` tests, whatever the outer environment says.
  - `test_a_child_gate_never_reads_memory_in_the_suite` first shows the stand-in works, because the child waits with the variable unset. It then shows the child doesn't wait with the fixture's environment.
  - `test_the_memory_copies_are_the_factorys` now also pins the constant and `memory_pressure()`'s source.
  - `_killed_at_its_gate`'s `try`/`finally` kills the loop and releases the blocking check when the assert fails.
- Contract: the variable is named once in `CONTRIBUTING.md` as the suite's own switch and kept out of `REFERENCE.md`, as the Constraints ask.
- Tests and commands: I read the diff and `build/round-1.gate.md`, which is green. I ran no tests myself.
- Done well: the child-gate test shows the stand-in works before relying on it, so it can't pass vacuously.
- NIT: tests/test_factory_gate.py:1096: the in-process test patches the shared `subprocess.run` global through `factory.subprocess`. That works under `monkeypatch`, but it is wider than needed. {robustness S low}
- NIT: tests/test_train.py:2132: the intent's open question about the other `train --run` and `autopilot --run` tests is not answered in the diff. Those tests keep their old cleanup. {tests M low}
