VERDICT: CHANGES

- CHANGE: tests/test_host_cases.py: `test_a_half_set_table_runs_nothing` (R2) can't fail. `_cases_table(...).split("run")[0]` cuts at the "run" inside pytest's tmp_path (`test_a_half_set_table_runs_not0`), not at the `run =` key. The config it commits ends mid-string (`scope = "…/bt/test_a_half_set_table_`), so it doesn't parse and `{"available": False}` comes back whatever the half-set rule does. Build the half table without splitting on a substring (for example, keep only the lines that don't start with `run = `, and for the other half those that don't start with `scope = `). Parametrise it over scope-only and run-only, and assert that the committed config parses with `tomllib`, so that `_cases_report()` reads it as unset because it is half-set.

## Notes

**Coverage by requirement:**

| Requirement | Test | Verdict |
|---|---|---|
| R1 | `test_config_resolution.py` | covered |
| R2 warning | `test_config_resolution.py` | covered |
| R2 read as unset | `test_host_cases.py` | vacuous (above); `test_surface.py` covers only the scope-only half, through `has_cases()` |
| R3–R6, R8, R9, R11–R15 | `test_host_cases.py` | covered |
| R7 | `test_host_cases.py` | covered |
| R10 | `test_host_cases.py`, not `test_findings.py` as the spec names | covered |
| R16, R17 | `test_land.py` | covered |
| R18 | `test_surface.py` | covered |
| R19 | `test_the_docs_name_a_hosts_cases` | covered |

- **Gate:** `build/round-1.gate.md` says `GATE: PASS` on attempt 2 (`./check.sh`, exit 0). The 80-line tail it keeps for that attempt holds no pytest count. Attempt 1 failed with `1 failed, 5125 passed, 30 skipped in 491.87s (0:08:11)`, on `test_each_command_sits_beside_its_handler[sdlc]`.
- **Run by me:** `uv run --group dev pytest "tests/test_host_cases.py::test_a_half_set_table_runs_nothing" -q`, with a temporary `--basetemp`: 1 passed. I then read the config it had written, which is the truncated one quoted above.
- **Checks:** the change has no `checks.md`.
- **D1** (re-recording `setup.json`) is an open default and doesn't affect the tests.

- NIT: tests/test_land.py: no test asserts the `- scope unread: <why>` line in `land-check`'s `shown`, which is what the person reads before saying yes; only the signal is asserted {tests S med}
- NIT: tests/test_host_cases.py: `BAD_SCOPES` has no case for a non-finite `cap_usd` (`Infinity`, `NaN`) or a `skills` that isn't a list of names, though `_host_scope()` has a branch for each {tests S low}
- NIT: tests/test_host_cases.py: no host repo path holds a space, so dropping `shlex.quote` in `_fill()` for `{out}` would pass every test {tests S low}
- NIT: tests/test_surface.py: `assert not listed or not {...} - names` repeats the assertion on the line above it {tests S low}
