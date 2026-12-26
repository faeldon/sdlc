VERDICT: PASS

No requirement is left without a test that would fail if the change were reverted.

- **`Fallback: <why>` line and `why` (the first outcome):** `test_a_remote_fallback_says_why` covers this. It has two cases. In the first, the remote prints an older reason and then a later one, and the last is the one kept. In the second, it prints nothing useful, so the line reads `no reason printed`. The test also checks that the line sits right before `Build:` and appears once, and that the JSON's `why` ends with the same text.
- **No `Fallback:` line when the remote decided:** `test_a_remote_round_gate_decides_on_its_own_exit` now asserts this.
- **Placeholders:** `test_a_fallbacks_reason_names_no_path_here` checks that a path on this machine reads as `<path-to-clone>/x`, so the reason goes through `_placeholders()`.
- **Install step timeout:** `test_the_install_step_times_out_before_the_job` fails if the playwright step has no `timeout-minutes`, or one not below the job's. It runs over every job in `gate.yml`.
- **Record shape and old `why` strings:** `test_a_remote_fallback_is_one_attempt` now expects a plain round attempt's keys plus one `Fallback`. The landing, bisect and weighed-fallback tests were updated to the new `why` text. The bisect test also checks the new line order.
- **Docstring and docs:** `tests/remote_gate.py` says a cancelled gate step is 75, and the REFERENCE, README and CONTRIBUTING lines were updated. These are prose and need no test.

## Notes

- The `Fallback:` tests use fake remotes that echo the exact "The remote gate couldn't run: …. The gate to run here: …." shape. I checked it against `tests/remote_gate.py` lines 803 and 809. That is the real format, so these are not invented replies. `remote_reason` reads only that fixed sentence from the remote's own output and uses no free-form agent text.
- Gate record `build/round-1.gate.md`: GATE: PASS, attempt 1, `./check.sh`, exit 0, 411.3s. I ran no tests myself.
- No `checks.md` exists, so there are no acceptance checks to judge.
- NIT: tests/test_factory_gate.py:~565: `test_a_remote_fallback_says_why` has no case where the reason is empty, such as "couldn't run: . The gate to run here". The code handles it, since `or "no reason printed"` catches it. {tests S low}
