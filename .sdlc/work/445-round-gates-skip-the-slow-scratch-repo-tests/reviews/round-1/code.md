VERDICT: PASS

I made no `- CHANGE:` findings.

## Notes
- The full-suite round mode works. With `SDLC_CHANGED=README.md` and `--round`, 809 of 6,949 tests are deselected, which matches the intent's 808 within one test. `testpaths` makes `pytest_addoption` load for a bare `pytest` too.
- Every Outcome has a test:
  - Trigger and non-trigger cases: `left_out()`, `deselect()` and the end-to-end `pytest --co` run.
  - The one trigger list, with its existence check and the load scan.
  - A plain run leaves nothing out.
  - The prompt-name widening, tested on `seen` and `sent` where they hold prompts and where they don't.
- The gate record for this round is a plain `./check.sh`, because the base branch had no `round_check`. So `./check.sh --round` was never run through the gate, but its `pytest --round` path is covered by `test_a_round_collects_a_files_tests_only_when_its_trigger_changed`.
- Passing an unknown argument to `check.sh` exits 2 before any step runs. `test_hand_gate.py` is updated to match the new pytest line.
- NIT: tests/round_gate.py:46: `left_out("")` treats an empty `SDLC_CHANGED` as "nothing changed" and leaves out everything. That matches the test, but the intent says "no `SDLC_CHANGED` at all" is the case that leaves out nothing. Check that the factory never sets it empty on a round with changes. {robustness S low}
- I ran `tests/test_round_gate.py` and `tests/test_prompt_paths.py` (12 passed), plus a `--co` run of the whole suite under `--round`. I did not run the gate.
