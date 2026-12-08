VERDICT: PASS

## Notes

Both of the intent's outcomes have a test that would fail without them. The landing resolution lost none of the change's tests.

- **`gate --land` and an unvouched record:** `test_gate_land_refuses_a_landing_record_it_didnt_write` covers the refusal made before the check runs.
  - Without that refusal, the check would run and create the marker, so `assert not marker.exists()` would fail.
  - The test also asserts the refusal names the record and the file's bytes are unchanged.
  - Its last step removes the forged record and shows the same call then runs the check, so the marker assertion can fail.
  - The later "this attempt was not recorded" refusal is already asserted elsewhere (`tests/test_land.py:2397`).
- **`Popen` scans:** `test_a_popen_breaking_a_rule_is_caught` would fail if `"Popen"` were dropped from `_subprocess_calls()`, because both expected line lists would come back empty.
  - It includes passing cases (`encoding=` named, binary mode) beside the failing ones.
  - It is `portable` through the module's `pytestmark`, as the other scan tests are.
- **The conflict resolution:** `_unlf_writes` keeps the base's signature and doesn't appear in the diff. The wider scans and the new test are all there.
- **Checks:** the change has no `checks.md`, `plan.md` or `decisions.md`.
- **The gate:** `build/land-2.gate.md` records `GATE: PASS`, `./check.sh`, exit 0, tree unchanged. The 80 lines of output it keeps show only plugin validation, so it gives no test count.
- **What I ran:** `uv run --group dev pytest -q -p no:cacheprovider tests/test_windows.py tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write` gave 161 passed.
