VERDICT: PASS

I found no Critical or Required issues. R1–R15 each have code in the diff, and a named test where the spec asks for one. The gate record `build/round-1.gate.md` is green. I ran no tests myself and left `checks.md` unrun, as the review rules require.

## Notes
- NIT: plugins/factory/scripts/landing.py:3357: the retry branch writes `retried`, `failed` and `failed_print` into the in-memory state during a reading. If a later step in that reading returns without `write_train`, the clear is lost and the next reading retries again. That is harmless, because the retry is idempotent. A short comment saying so would help. {robustness S low}
- NIT: plugins/factory/scripts/landing.py:3643: `_carry_fix` is called from `_train_eject` even when a fix was stored and `done: True`. That matches R2. It also means a fix that landed and was then ejected on a later gate is carried again, which is the intended behaviour. The docstring could say so. {docs S low}
- Done well: the carried file is vouched before it is written and read only while the ledger vouches for it. Its words come from the person's ticked line, never from the file. `--begin` refuses any other `--by` over a carried fix in the script itself, not only in the skill. The worktree print leaves out `runs/`, so a refusal's own `land-step.md` rewrite can't make it look changed. The retried-resolve path reuses the `replayed` handling instead of adding a new one.
- The spec's tests all exist in `tests/test_train.py`, `tests/test_land.py` and `tests/test_autopilot.py`, and `test_train_run_stops_at_a_refusal` is gone.
- I read the diff and the README changes. I ran no tests or commands beyond reading.
