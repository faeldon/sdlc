VERDICT: CHANGES

- CHANGE: tests/test_modules.py:693: R9 and R10 say `_serve` and `shots` pass no `jobs`, so the UI commands get no `SDLC_CPUS` from the script, but no test would fail if either passed `child_env(2)`; extend `test_every_host_command_gets_child_env` to assert the `child_env` call has no arguments in `_run_setup`, `_serve` and `shots`, and passes `jobs` in `_run_check` and `_claude`

## Notes

- NIT: tests/test_windows.py:336: `test_every_factory_module_is_a_windows_script` checks only `parking.py`, while `run_state.py` and `autopilot.py` are factory modules missing from `SCRIPTS`, so the name claims more than it proves (the spec chose the name, and `notes.md` already records the omission) {tests S low}

**Requirement coverage**

| Requirement | Covered by | Status |
|---|---|---|
| R1 | `PARKING_NAMES` param and `test_the_park_and_readiness_live_in_parking` | covered |
| R2 | `parking` params (loaded by path, reads nothing while loading, never loads `sdlc.py`) and the bound-live line | covered |
| R3 | `PAIRS` row, with `PARKING_PY` added to the other factory rows' siblings | covered |
| R4 | `test_parking_defines_no_constant`, `test_the_park_records_names_stay_pinned` | covered |
| R5 | `test_park_and_ready_stay_factory_commands` | covered |
| R6 | existing tests; the diff changes only the paths to moved names and stand-ins | covered |
| R7 | two sections in `checks.md` | covered |
| R8 | `test_child_env_drops_the_markers_and_sets_the_share`, `test_one_env_builder`, the markers test | covered |
| R9 | the AST test proves `child_env()` is used; `jobs` is proven for the check and `claude` by behaviour tests | gap for `_serve` and `shots` (the CHANGE above) |
| R10 | `test_setup_sees_no_marker_and_no_share`, `test_check_sees_no_marker` | covered for setup and check; the UI half is the same gap |
| R11 | `test_the_parking_docstring_holds_the_rules` | covered |
| R12 | `test_the_docs_point_to_the_parking_module` | covered |
| R13 | `test_every_factory_module_is_a_windows_script` and the existing `SCRIPTS` rules | covered |

**Checks in `checks.md`** (read, not run)
- **"No test is removed or renamed (R7)":** I expect it to pass. It can fail on a deleted `def test_` line that isn't added back, and it leaves the tree unchanged.
- **"No test is skipped (R7)":** I expect it to pass. It can fail on an added `skip`, `skipif` or `xfail` mark, and it leaves the tree unchanged.

**The run:** `build/round-1.gate.md` records `GATE: PASS`, `./check.sh`, exit 0, 297.0 s, tree unchanged. Its last 80 lines show only plugin validation, so it gives no test count. I ran no tests; the finding rests on reading the tests and searching them for `SDLC_CPUS` and `child_env`.
