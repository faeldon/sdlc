VERDICT: PASS

There is no `checks.md` in the change folder, so there were no acceptance checks to read.

## Notes
- The spec's Outcome has four behaviours. I checked each against the code and ran the tests behind it.
  - **`Fallback:` line:** a remote that exits 75 now gets `Fallback: <why>` in the gate record, written just before `Build:` through `_placeholders()`. The text is the remote's own reason, or `no reason printed`. The output's `why` ends with the same text, and a record with no fallback has no such line.
  - **Install timeout:** `gate.yml`'s playwright install step has `timeout-minutes: 4`, under the job's 15. The step-timeout test and `test_the_budget_fits_the_gate_timeout` both pass.
  - **Docstring:** `tests/remote_gate.py` now says a cancelled gate step, or a setup step that timed out, is a 75.
  - **Tests:** there are tests for the `Fallback:` line (with a reason, with none, and with a path on this machine) and for the install step's timeout.
- The gate record `round-1.gate.md` is PASS, from `./check.sh`. I did not rerun the suite.
- The mirror's `gate.yml` has to be updated after the landing. The intent already lists that as a `- PERSON:` step, and I raised no finding for it.

## Evidence
- **Gate record:** `build/round-1.gate.md` shows `GATE: PASS`, with exit 0 from `./check.sh`.
- **Tests run:** I ran the named tests with `-n 2`: the fallback tests in `tests/test_factory_gate.py` (`-k` matching `fallback_says_why`, `reason_names_no_path` and `remote_fallback`), plus `test_the_install_step_times_out_before_the_job` and `test_the_budget_fits_the_gate_timeout` in `tests/test_remote_gate.py`. All 6 passed.
- **`remote_reason()` on the real format:** I called it directly on the line `remote_gate.py` prints, "The remote gate couldn't run: <why>. The gate to run here: <cmd>." It returned `the run was cancelled` for a cancelled-run line. For a reason with an inner full stop, `ValueError: bad. thing`, it kept the inner text and dropped only the closing period. The last matching line wins, and no matching line gives `no reason printed`.
- **Other hardcoded `why` strings:** the existing assertions in `tests/test_factory_gate.py` were updated to end `: no reason printed`, which matches the code.
