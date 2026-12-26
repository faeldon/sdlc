VERDICT: PASS

I made no `- CHANGE:` findings. I didn't run any tests; I read the diff and `build/round-1.gate.md`, and the gate there is green (`./check.sh`, exit 0).

The outcome's four points are all covered, and each has a test that would fail without it.
- **`Fallback:` line:** `_gate_step()` takes the reason with `remote_reason()`. It passes it through `_placeholders()` and writes `Fallback: <why>` just before `Build:`, with the same text on the JSON's `why`. `test_a_remote_fallback_says_why` covers a last-line-wins case and the `no reason printed` case. `test_a_fallbacks_reason_names_no_path_here` covers the placeholder rule.
- **No line without a fallback:** the remote-decided test (`test_a_remote_round_gate_decides_on_its_own_exit`) asserts there is none.
- **Parser matches the remote's output:** `remote_reason()` splits on the text `tests/remote_gate.py:803` prints, "The remote gate couldn't run: {why}. The gate to run here: …". The last-line choice, the trailing `.` and the empty case are handled.
- **`gate.yml`:** the playwright install step has `timeout-minutes: 4`. `test_the_install_step_times_out_before_the_job` checks it is set and below each job's timeout.
- **Verdict stays 75:** a timed-out install step reads as 75 via `verdict()`'s non-success branch, so no verdict changes.
- **`remote_gate.py` docstring:** it now covers a cancelled gate step, a timed-out setup step and the `Fallback:` line.

## Notes
- NIT: plugins/factory/scripts/factory.py:7277: `remote_reason()` reads reasons only from output the remote itself printed. A reply from some other remote script that prints a different sentence gets `no reason printed`, which is honest but loses its text. Two tests (`test_a_remote_fallback_says_why`, `test_a_fallbacks_reason_names_no_path_here`) use invented one-line replies. They are enough for a line the repo's own `remote_gate.py` prints, so this is only worth revisiting if hosts supply their own remotes. {robustness M low}
- The PERSON step is still open: update the mirror's `gate.yml` after the landing. Until then every remote gate falls back, as the intent says.
- Done well: the parsing constants are named once next to `REMOTE_FALLBACK_EXIT`. The existing fallback tests were updated precisely, not loosened.
