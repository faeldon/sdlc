VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The gate record `build/round-1.gate.md` is PASS, from `./check.sh` with exit 0. I didn't rerun the gate.
- The spec names no command a person would run for this. The closest path is `cmd_gate()` given a remote that exits 75, which the new tests exercise.
- The `Fallback:` line is written beside the `Remote:` slot, just before `Build:`, as the Outcome asks.
- Outcome items, all met in the diff:
  - **`Fallback:` line:** `remote_reason()` and `cmd_gate()` write `Fallback: <why>` from the last "The remote gate couldn't run: " line, or `no reason printed`.
  - **`why` in the JSON:** it ends with the same reason.
  - **Path handling:** the reason goes through `_placeholders()`, so a path on this machine reads as its mark.
  - **No-fallback records:** a record with no fallback has no `Fallback:` line.
  - **`gate.yml`:** the playwright install step has `timeout-minutes: 4`, under the job's 15.
  - **`remote_gate.py` docstring:** it now says a cancelled gate step is 75 too.
- The parser matches what the remote really prints. `tests/remote_gate.py:803` and `:809` print "The remote gate couldn't run: {why}. The gate to run here: {local}.", which `REMOTE_SAID` and `REMOTE_SAID_END` split on.
- The spec's `- PERSON:` follow-up is a manual step that isn't in the code: after landing, update the mirror's `gate.yml`.

## Evidence
I read the intent and the full diff for `.github/workflows/gate.yml`, `plugins/factory/scripts/factory.py`, `tests/remote_gate.py`, `tests/test_factory_gate.py` and `tests/test_remote_gate.py`. I ran these tests with uv and pytest, and all 5 passed:
- `test_a_remote_fallback_says_why`, which covers both the reason case and the no-reason case
- `test_a_fallbacks_reason_names_no_path_here`
- `test_a_remote_fallback_is_one_attempt`
- `test_the_install_step_times_out_before_the_job`
- `test_the_budget_fits_the_gate_timeout`

The pytest `-k` filter I passed also applied to the explicitly named `test_remote_gate.py` tests. They were collected and ran anyway.
