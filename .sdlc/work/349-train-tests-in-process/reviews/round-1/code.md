VERDICT: CHANGES

- CHANGE: [contract] tests/test_land.py:148: The spec, under *Contracts touched* ("The scripts run on Windows"), says the guard and the parity tests that need no shebang `claude` are marked `portable`. Only the guard test is. `test_in_process_sdlc_answers_as_the_script_does` (line 148) and `test_in_process_sdlc_gets_the_env_the_script_would` (line 161) need no stand-in `claude`, and `plan.md` records no departure. Without the mark, Windows CI runs the existing portable tests through the stand-in but never checks that it matches the real call there. Add `@pytest.mark.portable` to both.

## Notes

**Requirements:** I found code for R1–R9 and R12, and tests for R1–R9.
- **R10 and R11:** `git status` shows no change to `scripts/`, `plugins/`, `test_adoption.py` or `uv_run.py`. The diff to the two test files removes no test.
- **Open defaults:** I reviewed against D1 and D2 as assumed. Both look right to me.
- **Timing:** neither target (half the test time, no test over 20s alone) has been measured. The builder's profile in `notes.md` suggests "at most half" may be missed, because git calls take most of the remaining time. The person's Verification run would settle it.

**Nits**
- NIT: tests/in_process.py:149: `_DEPTH[0] += 1` comes after `os.chdir` and the env swap inside the `try`, but the `finally` always decrements. A missing `cwd` leaves the counter at -1 for the rest of that worker, so `git_calls()` then counts a later call's in-process git calls. Increment just before the `try`. {robustness S med}
- NIT: tests/in_process.py:46: the `("board", "_HISTORY")` reset does nothing, because `sdlc` has no `board` attribute (`_load_board()` loads a fresh module on each call). The comment above says `sdlc` binds it; correct the comment or drop the entry. {tests S low}
- NIT: tests/test_land.py:265: the docstring says "each reset one is emptied", but the test asserts only `_TRUNKS` and `_READERS`. {tests S low}

**Done well**
- The stand-ins go through each script's own `main()` and take the step's environment from `landing._run_env()` rather than copying it, so argv parsing and `take_markers()` are still exercised.
- The `Popen` guard makes an accidental real script process fail loudly instead of just running slowly.

**Tests and commands run**
- `git status`, `git diff`, and greps over the scripts and tests.
- `uv run --group dev pytest -q tests/test_land.py -k "in_process_sdlc_gets or module_cache or script_process_outside or boundary_set or git_calls_leaves or in_process_step"`: 7 passed.
- I did not run the gate. `build/round-1.gate.md` records PASS with exit 0 at round scope (`./round-check.sh`). The lines it keeps show no test count.
