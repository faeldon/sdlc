VERDICT: PASS

I read the whole landing diff against R1–R17. It matches the spec: the record holds only `deploying` or `stopped`, and the deploy lock is held until the outcome is written. I found nothing that needs rework.

## Notes
- **Landing conflicts:** the two resolutions in `build/land-1.md` are sound. The `scripts/board.py` docstring keeps the `instructions` text (485) and the `deploys` text (488). `tests/test_status.py` has the 488 constants and the kept ranked-instruction tests (485).
- **R16:** the `grep` over `scripts`, `plugins/factory/scripts`, `skills` and `plugins/factory/skills` prints nothing.
- **R5, R6:** `cmd_close` lets the lock go in a `finally`, and `_step_deploy` reads the entry only after it holds the lock. `started` is written under `_main_lock()`, and the entry is read again there. This closes the race with a close that took the lock just as another let it go, so a deploy never runs twice.
- **Gate:** I didn't run the gate. I read its record, `build/land-1.gate.md`, which says PASS.
- **Tests run:** `tests/test_deploy.py`, 48 passed. I did not run the `checks.md` sections.
- **Done well:** `_stopped()` is pure and reads nothing into what the deploy printed. A deploy's own process group is killed on timeout.
- **NIT:** `scripts/closing.py:1137`: `_running()` is a one-line helper used once, and could be inlined in `_open_deploys`. {refactor S low}
