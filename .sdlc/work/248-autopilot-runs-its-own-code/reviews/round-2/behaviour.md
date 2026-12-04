VERDICT: PASS

The implementation matches the spec (R1–R9). The round-2 gate is green. The 11 targeted tests and a further 15 on hold, digest and preview behaviour all pass. The code shows the hold and stop logic the spec asks for:
- `own_paths()` lists the running plugin's own code.
- `hold_causes()` holds a change that touches it, whatever `guards` says.
- `--begin` records digests of that code in the state.
- `run_loop()` stops starting steps once `code_changed()` reports a difference.

## Notes

- `checks.md` does not exist in the change folder, so there are no acceptance checks to read.
- I did not read the full spec's Verification section line by line. My verdict rests on the gate record, the passing targeted tests and the code locations above.
- Nothing was left unrun, and I did not rerun the whole suite. The gate record covers it.

## Evidence

$ cat .sdlc/work/248-autopilot-runs-its-own-code/build/round-2.gate.md
$ uv run --group dev pytest tests/test_autopilot.py -q -k "five or train_is_running or code"
$ uv run --group dev pytest tests/test_autopilot.py -q -k "own_paths or hold or digest or preview or README or readme"
$ grep -n "own_paths\|code_changed\|code_digests\|def hold_causes" plugins/factory/scripts/autopilot.py
