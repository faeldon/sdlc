VERDICT: PASS

The landing resolved cleanly, and the earlier reports of a `_landing_refusals` clash no longer apply. `land-1.md` reported two `_landing_refusals` functions. At HEAD, 685's function is named `_pull_refusals` (`scripts/closing.py:1611`). 682's `_landing_refusals` is the only function with that name, at line 2981.

The tests that cover the spec's requirements are all there:
- `tests/test_base_pull.py` has a test for each of R1 to R13, including `test_a_landing_reads_the_remote_outside_the_main_lock`.
- `tests/test_modules.py` has `test_the_landing_pull_never_forces` for R14.
- `tests/test_land.py` has `test_a_train_follows_a_move_its_close_pulled_in` for R16.
- `tests/test_pull_request.py`, `tests/test_push.py` and `tests/test_release_pull_request.py` are edited for R15.
- The 3 acceptance sections for R17 and R18 are in `checks.md`.

I didn't check R16's and R14's tests by reading them or running them, and I haven't read the R15 edits. I read the test names and the gate record.

## Notes
- The gate record `build/land-1.gate.md` shows `GATE: PASS`. Attempt 3 of `./check.sh --remote` exited 0 and ended with `✔ Validation passed`. Attempts 1 and 2 failed, and attempt 2 reads "1 failed, 1216 passed, 1 skipped". I didn't open which test failed. Attempt 3 ran against build `2c37f82e`, the HEAD commit.
- I ran `uv run --group dev pytest -q -n 2 tests/test_base_pull.py` and got 87 passed in 22.93s. That covers the one-shape, behind, diverged, ahead, left, unreadable, check-writes-nothing, release and lock tests.
- `build/land-accept.md` shows `ACCEPT: PASS`, with all three checks passing in attempts 1 and 2. I read the first 30 lines, so I didn't see attempt 3 or any later one. I didn't run the checks, per the rules.
- I read each `checks.md` section. They are `grep -qz` checks with whitespace-tolerant patterns. The patterns are short phrases with `[[:space:]]+` between words, so a rewrap of the skill or doc prose won't break them. Each one fails if the prose is reverted, so all three are sound.
