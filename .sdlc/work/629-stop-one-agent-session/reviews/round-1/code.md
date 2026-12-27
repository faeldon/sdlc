VERDICT: PASS

I found nothing that needs a change. I read the diff against R1–R16 and the gate record, which is green. I ran no tests myself.

## Notes
- The code covers each requirement I checked, and each has a test in `tests/test_factory_stop.py`, `test_skills.py`, `test_modules.py` or the autopilot tests. I read the test names and the code, not the test bodies, so I did not check that each test fails without its code.
  - **R1/R2/R9:** `cmd_stop` writes the request, polls the lock and signals nothing.
  - **R3:** `_stopped_figures` falls back to token counts, counts each `message.id` once, and gives a null cost.
  - **R4/R5/R7:** the stop record is vouched before it is written. `person_stop_problems` reads a stop as a `rerun`, and `cmd_rerun` refuses in every case R7 lists.
  - **R8:** `_live_sessions` counts a session only while its same-token lock is held.
  - **R10/R11/R12:** `_end_child` sends `SIGINT`, waits `STOP_GRACE`, then kills. It calls `terminate()` on Windows, and `signal` is imported inside the function. The timeout is checked in the same poll as the stop request.
  - **R14:** `_busy` sweeps session records and stop requests whose lock is gone, and keeps any whose lock is held.
- D1 (exempting `stop`'s git reads from the R10 scan) and D2 (`FACTORY_BUDGETS["build"]` raised to 31,700) are reasonable defaults. I left them as they stand.
- `STOP_GRACE` was renamed to `SERVE_GRACE` for the `[ui]` serve code so the new `STOP_GRACE` doesn't clash with it. The gate shows no breakage from it.
- The change is well scoped: it reuses `_ticket_alive`, `_vouch`, `_write_atomic` and the existing problem path in `cmd_agent`, and adds no new kill path outside the agent that started the child.
- Not checked: the `checks.md` sections for R15 and R16, which only `factory.py accept` runs, and the paid manual run in Verification.
