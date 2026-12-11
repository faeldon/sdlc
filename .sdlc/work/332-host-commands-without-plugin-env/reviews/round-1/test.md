VERDICT: CHANGES

- CHANGE: tests/test_hand_gate.py: R9 requires the `Python:` line to come from the environment given to the check, and no test fails if it comes from `os.environ` instead. `test_the_record_names_the_python_the_check_finds` prepends `fakebin` to the whole `PATH`, so `python_found(os.environ)`, `python_found(child_env())` and `python_found(host_env())` all find the same file. Add a case where this process looks started in a fake plugin environment (monkeypatch `sys.prefix` and `sys.base_prefix`), that environment's `bin` holds a `python` first on `PATH`, and the person's `python` comes after it. Assert both gates' records name the person's.
- CHANGE: tests/test_hand_gate.py: R9's `python3` fallback has no test; deleting `or shutil.which("python3", path=path)` from both copies leaves every new test passing, and the pin still matches. Add a case with a `PATH` folder holding only an executable `python3` (`python3.exe` on Windows) and assert `python_found()` returns it, for `sdlc` and `factory`.

## Notes

**Coverage by requirement**

| Requirement | Proved by | State |
|---|---|---|
| R1, R2 | the `test_host_env_*` tests in `tests/test_windows.py`, portable through the module mark | Covered: front and deeper entries, empty entry, text-prefix sibling, a person's own venv, no venv, absent `PATH`, Windows casing and slashes |
| R3 | `test_the_copies_of_host_env_are_sdlc_s` | Covered |
| R4, R5 | `test_every_core_host_command_gets_host_env` | Covered; it also fails if it finds fewer call sites than expected |
| R6, R7 | the two new tests in `tests/test_autopilot.py` | Covered; both would fail on `os.environ` |
| R8 | `test_a_host_command_finds_the_persons_python` | Covered; the builder reports seeing it fail with the strip disabled, which I did not repeat |
| R9 | the two new tests in `tests/test_hand_gate.py` | Partly covered: the two gaps above |
| R10 | `test_the_docs_point_to_the_parking_module` | Covered for the README and `AGENTS.md`, which is the check the spec names |

- NIT: tests/test_modules.py:617: nothing checks R10's `docs/REFERENCE.md` paragraph; a one-line assertion that it names `Python:` and `VIRTUAL_ENV`, or a `checks.md` section, would cover it {tests S low}
- NIT: tests/test_modules.py:620: `test_the_docs_point_to_the_parking_module` now also checks `host_env()`, which its name doesn't say {style S low}

**Checks:** the change folder has no `checks.md`, so there were none to judge.

**The gate:** `build/round-1.gate.md` records `PASS`, `./round-check.sh`, `Scope: round`, exit 0. Its 80-line tail holds only the plugin validation output, so I couldn't read a test count from it.

**Tests I ran**, in the foreground, with `uv run --group dev pytest -q -p no:cacheprovider`:
- `tests/test_windows.py -k host_env`, given together with the other new tests' names: 7 passed, 245 deselected. The `-k` filter also deselected the other named tests.
- The new and extended tests in `test_modules.py`, `test_autopilot.py`, `test_hand_gate.py` and `test_adoption.py`, plus `test_the_record_is_the_factorys_shape_line_for_line`, by name without `-k`: 9 passed.

The two CHANGE items come from reading the tests and code; I didn't mutate any file to demonstrate them.
