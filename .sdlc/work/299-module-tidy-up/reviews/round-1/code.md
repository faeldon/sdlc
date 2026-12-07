I'm reviewing change 299: the diff is read and the named tests pass, so I'm writing up the findings now.

VERDICT: PASS

## Notes

- NIT: .sdlc/config.toml:60: the `retro.indicators` comment still says function heat reads "the four scripts", and `FILES` now holds eight; say "the scripts `function-heat.py` lists" {docs S med}
- NIT: plugins/factory/scripts/parking.py:197: a `RESOURCE:` or `HOLDER:` made only of control characters passes the `all(out.values())` check and is then stripped to an empty string, so `status` would print "parked on , held by"; fall back to `"unknown"` as `read_busy()` does, in both copies {robustness S low}
- PREEXISTING: [contract] plugins/factory/scripts/landing.py:15: the module docstring still calls `_run_check()` "the only place it runs a host's command", but `open-seed`'s `_run_setup()` and `shots` run host commands too

**Done well:**
- The new tests glob the script folders instead of naming files, so a module split out later fails until it is listed.
- The ESC record was added to `PARK_RECORDS`, so the two readers are also checked against each other on it.
- `CONTROL_RE` is pinned in both name lists.

**Checked:**
- Each Outcome bullet has code, and the new behaviour has tests.
- The `specifying()` and `_checked_now()` refactors write and read the same things as before.
- The `TOP = 12` cut is already open as D1, so I haven't raised it again.

**Ran:**
- `tests/test_modules.py -k "park or shared_name or record"`: 34 passed.
- `tests/test_function_heat.py` and `tests/test_windows.py -k "factory_module or windows_script or evidence_limit"`: 3 passed.
- The gate record shows PASS on attempt 2. Attempt 1 failed only on the `AGENTS.md` line width, and I did not rerun the gate.
