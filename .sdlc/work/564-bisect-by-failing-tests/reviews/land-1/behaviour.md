VERDICT: PASS

I found no failures. I ran the change's end-to-end path and its named tests. I read both acceptance checks and expect both to pass.

## Notes
- **`bisect_check is set`:** I expect it to pass. `.sdlc/config.toml` line 18 is exactly `bisect_check = "./check.sh --failed"`. The comment lines above it say "pass only settles the bisect". The earlier land-accept record shows it passing as exit 0, by precheck and by train.
- **`docs name bisect_check`:** I expect it to pass. `docs/REFERENCE.md` names `bisect_check` at lines 33 and 725–730. The earlier land-accept record also shows it passing as exit 0. I did not re-run either check.
- **The gate:** I did not re-run it. `build/land-1.gate.md` records it as PASS.
- **Not run:** a real train bisect, meaning a live landing with a red tip. The `train.py` logic is covered by the 31 passing tests below.

## Evidence
- **Path run:** I wrote a scratch gate record with one `FAILED tests/test_failed_gate.py::<id>` line and a `1 failed ... in 1.00s` summary. I set `SDLC_RED_GATE` and `SDLC_RED_ATTEMPT=1` and ran `./check.sh --failed` with `SDLC_CPUS=2`. It printed "running pytest alone, on the 1 test id attempt 1 of the red gate names". Pytest then ran only that one test, which passed ("1 passed in 1.95s"). This matches the spec's R11 and R12. My pipe lost the exit status, so the pass rests on pytest's "1 passed" line.
- **Fallback:** `tests/failed_gate.py` with an unreadable record path printed "running the whole check: couldn't read …" and exited 1. That is the whole-check fallback the Outcome describes.
- **Argument handling:** `./check.sh --bogus` exited 2 with the usage line `[--round | --rest | --failed]`.
- **Code read:** I read the `git diff 2040b48...HEAD` for `train.py` and `factory.py`. These behave as the intent's Constraints say:
  - `covers()` excludes a bisect's PASS from the tip gate and from `train_record`.
  - `_named_gate` counts a bisect verdict only below the tip, and only while its `Bisects:` line names the current red.
  - `bisect_for()` reads the command from the base branch with `_base_command`, and returns `None`, so `check` runs, when no record is found.
  - `BISECT_ENV` is stripped from every other child in `child_env()`.
  - `Scope: bisect` and `Bisects:` appear in the attempt record.
- **Tests:** I ran `pytest -k "bisect or failed"` on `tests/test_train.py` and `tests/test_failed_gate.py`. All 31 passed.
