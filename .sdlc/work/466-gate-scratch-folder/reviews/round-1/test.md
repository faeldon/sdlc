VERDICT: PASS

I found nothing that needs changing. Each requirement with a testable outcome has a test that fails without the code, and the three new tests pass.

- **R1, set to a folder** (`SDLC_SCRATCH` puts the suite's temp files under it): `test_check_puts_the_suite_temp_files_under_sdlc_scratch` asserts the pytest step's `tempfile.gettempdir()` equals the scratch folder. Without the `export TMPDIR` line it would be the caller's `sys` folder, so it fails.
- **R1, unset or empty** (`check.sh` behaves as today): `test_check_leaves_the_temp_folder_alone_without_sdlc_scratch` covers both cases and asserts the temp folder stays the caller's `TMPDIR`.
- **R2, refusal** (a set path that isn't a writable folder is refused before any step): `test_check_refuses_an_sdlc_scratch_that_is_no_folder` covers a missing path and a file. It asserts exit 2, stderr naming `SDLC_SCRATCH` and the path, and `steps == []`, so no `uv` step ran, ruff included.
- **R3, reaching every gate:** this needs no code. `host_env()` and `child_env()` already pass the environment through, as the plan says.
- **R4, the docs:** `docs/CONTRIBUTING.md` gains the section. It has no test, which is reasonable for prose.

The tests can fail. The stub `uv` does record the pytest step, because its logged arguments contain ` pytest `, and the single-match unpack (`[line] = …`) would raise if the step were missing. Each test runs a copy of `check.sh` in its own `tmp_path`, so they share no state.

## Notes

- Gate record `build/round-1.gate.md`: `GATE: PASS`, `./check.sh --round`, exit 0, Scope: round, 239.4 s. I read it for the result and did not run the gate myself.
- I ran only the new tests: `uv run --group dev pytest tests/test_round_gate.py -q -k scratch`, with `SDLC_CPUS=1`. 3 passed, 9 deselected.
- There is no `checks.md` for this change.
- NIT: tests/test_round_gate.py:~196: the refusal's "not writable" branch (`-w`) isn't tested, only missing and not-a-directory. A read-only folder case would cover it, but it is unreliable when run as root. {tests S low}
