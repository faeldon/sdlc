VERDICT: PASS

The preview names the code the run runs and holds it whatever `guards` says, and the 13 targeted tests pass. The gate record is green.

## Notes
- `checks.md` does not exist in the change folder, so there are no acceptance checks to read or run.
- The preview's "Bounds" line prints `$None or None hours`. This is the existing wording when no dollar or hour cap is set, not something this change added. I'm not raising it as a CHANGE.
- The preview lists the code paths as `.claude/worktrees/248-.../scripts/` and so on. That is correct for a run started from a worktree, since the preview shows the running plugin's real root.
- I did not run the whole suite. The gate record covers it: `./check.sh`, exit 0, PASS.

## Evidence
$ cat .sdlc/work/248-autopilot-runs-its-own-code/build/round-1.gate.md
$ uv run --quiet --script plugins/factory/scripts/factory.py autopilot --preview
$ uv run --group dev pytest tests/test_autopilot.py -q -n auto -k "own_paths or running_code or runs_the_code or never_lands or digests or code_changes or begun_without or preview_names or docs_hold or outside_the_running or quotes_the_preview"
$ ls .sdlc/work/248-autopilot-runs-its-own-code; cat .sdlc/work/248-autopilot-runs-its-own-code/checks.md
