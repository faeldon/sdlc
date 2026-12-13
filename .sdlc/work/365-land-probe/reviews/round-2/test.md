VERDICT: PASS

## Notes

Every change kept from round 1 was made:
- **Base branch from the main checkout (security and behaviour):** `run_probe()` now takes it from `factory.main_checkout(worktree)`. `test_a_change_naming_its_own_base_still_gets_the_base_branchs_probe` covers the exploit. It would fail with the old `factory._base(worktree)`, because the change's own `probe.sh` would answer `pass`.
- **Unread answers at the signal level (R6, R7):** `test_an_unread_probe_is_a_signal_that_stops_an_auto_landing` covers a non-zero exit and an unknown last line. It checks the `probe` signal, `clear` false, the shown line and the `--by auto` refusal.
- **Base branch tip versus merge base (R3, R4):** `test_the_probe_runs_the_base_branchs_tip_given_the_fork` moves `main` after the fork. It checks that the tip's script answers and that `{base}` is still the fork.
- **AGENTS.md `[cases] scope` sentence (docs):** it now reads as the kept change asked.

The three nits handed to the builder are also covered:
- **stdin:** a pipe holding text is now on fd 0.
- **Non-UTF-8 output:** a probe prints invalid bytes, both above an answer and as the last line.
- **`--by autopilot`:** the test now checks that its readiness read starts no probe.

One round 1 nit is still true:

- NIT: tests/test_land.py: nothing interrupts `communicate()`, so the `BaseException` arm that kills the probe's group on Ctrl-C could be removed unnoticed {tests S low}

**Checks:** the change has no `checks.md`, so there were none to judge.

**Gate and runs**
- `build/round-2.gate.md` records `GATE: PASS` for `./round-check.sh`, `Scope: round`, exit 0. The last 80 lines it keeps show no pytest count, so I can't quote one for the gate.
- I ran `uv run --group dev pytest -q tests/test_land.py -k probe`: `40 passed, 195 deselected in 65.76s`.
- I judged that the new tests would fail without the fixes by reading the code. I didn't mutate anything, since this review is read-only.
