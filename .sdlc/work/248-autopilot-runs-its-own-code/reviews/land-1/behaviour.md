VERDICT: PASS

The spec names no end-to-end command, so I ran the closest path: the tests for each requirement. All 15 selected autopilot tests pass. They cover R1–R9: `own_paths`, the hold whatever `guards` says, a run never landing the code it runs, the digests at `--begin`, the run ending when its code changes, a run begun without digests, the preview line, and the docs wording. The diff matches the spec's design: `own_paths()`, `code_digests()`, `code_changed()`, the new cause in `hold_causes()`, the check in `run_loop()` and `end_reason()`, `own_line()` in the preview, and the doc edits.

## Notes
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- The gate record for this build is green: `build/land-1.gate.md`, and the round-2 record, both `GATE: PASS`.
- R7's whole-file check rests on the gate's full pytest run, which I cite and did not rerun.
- I did not fire a live `--run`, because the plugin is read in place and an edit would affect it. The in-process loop tests cover R3 and R5.

## Evidence
$ cat .sdlc/work/248-autopilot-runs-its-own-code/build/land-1.gate.md
$ cat .sdlc/work/248-autopilot-runs-its-own-code/build/round-2.gate.md
$ git diff dc06ef01821c99277a8640c2f36541a96726ce75...HEAD -- plugins/factory/scripts/autopilot.py
$ uv run --group dev pytest -q tests/test_autopilot.py -k "own_paths or running_code or runs_the_code or never_lands or code_changes or without_digests or digests or preview_names or docs_hold or skill_quotes or default_guards"
