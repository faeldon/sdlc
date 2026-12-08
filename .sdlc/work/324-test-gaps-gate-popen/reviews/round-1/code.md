VERDICT: PASS

## Notes

Both of the intent's outcomes have code and a test, and I found nothing Critical or Required.

**`gate --land` and an unvouched record**
- `test_gate_land_refuses_a_landing_record_it_didnt_write` forges `build/land-1.gate.md` with no ledger line. It asserts the refusal names the record, the check's marker file is never created and the record's bytes are unchanged.
- By reading the code, removing the early refusal at `factory.py:5763` would fail the test. The check would run and create the marker, even though the later refusal at line 5810 would still exit 1.

**Windows scans and `Popen`**
- Both scans now go through `_subprocess_calls()`, which reads `run` and `Popen`, including a bare `Popen(...)` name.
- `SCRIPTS` includes both files holding the existing `Popen` calls, `factory.py` and `landing.py`.
- The module-level `pytestmark` makes the new scan test `portable`.

**Done well**
- The land test ends by removing the forged record and showing the same gate then runs the check. This rules out a refusal caused by something else in the setup.
- The scan test includes calls that must pass (text mode with an encoding, and binary mode) alongside the ones that must be caught.

**Tests and commands run**
- `pytest tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write tests/test_windows.py::test_a_popen_breaking_a_rule_is_caught`: 2 passed, and the tree was unchanged afterwards.
- I read `git diff`, `git status` and `build/round-1.gate.md`, which records `./check.sh` as PASS. I did not run the gate.
