VERDICT: PASS

The change does what the intent's Outcome says. I found no CHANGE, DECISION or FINDING.

- **Idle train card:** a train landing in flight with the run lock free goes under Needs you, and its next step tells the person to rerun `/sdlc-factory:land NNN`. With the lock held it stays under Landing, marked unattended. A stop the loop recorded reads as before. `status` and the board place the change in the same section, because `status` now tries the lock too, once per reading.
- **Upgraded run:** a Tier 2 change at `plan` that has a `round-<P>.upgraded.md` file now gets the next step that names `/sdlc-factory:build NNN`. A plain Tier 2 at `plan` still gets `/sdlc:spec`.
- **Cost file:** `cost()` and `run_cost()` now read the file as bytes. A line with an undecodable byte raises `ValueError`, so it is counted as unknown like a line that won't parse. The test confirms the two functions agree.
- **Gate:** the gate record (`land-1.gate.md`) is `GATE: PASS`, and I did not rerun it.

## Notes
- The change has no `checks.md`, so there was nothing to read or expect there.
- I ran only the tests the change added or touched in `tests/test_board.py`: the idle-train test for both stages, the upgraded-run test, the undecodable-byte cost test, the run-lock name pin, the no-lock-probe test, the train-of-three test and the precedence table. All 8 passed.
- The spec names no other end-to-end path, so those tests are the closest run.
- `bytes.splitlines()` splits on fewer separators than `str.splitlines()`, which also splits on characters like `\u2028`. Both copies changed together, so they stay in step, and the effect is negligible.

## Evidence
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_board.py -k "wont_decode or upgraded_run_at_plan or no_loop_running or run_lock_name or no_train_no_lock or train_of_three or precedence"
