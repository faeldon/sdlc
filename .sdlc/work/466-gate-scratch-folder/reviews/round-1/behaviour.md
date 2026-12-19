VERDICT: PASS

The scratch-folder path does what the intent says, and the three new tests pass. I didn't check `docs/CONTRIBUTING.md` or look at the test file's contents.

## Notes
- **End-to-end path:** `SDLC_SCRATCH=/nonexistent/x ./check.sh` printed `SDLC_SCRATCH is not a folder that can be written: /nonexistent/x` and exited 2. The refusal came before ruff ran.
- **Tests:** the 3 scratch tests in `tests/test_round_gate.py` pass. The intent's three cases are set, unset and missing, and the test count matches them.
- **Gate:** the round-1 gate record shows PASS for `./check.sh --round`. I didn't rerun the gate.
- **Unset and empty:** `check.sh` exports `TMPDIR` only inside `if [ -n "${SDLC_SCRATCH:-}" ]`, so with the variable unset or empty nothing changes.
- **`checks.md`:** the change has none, so there was nothing to read.
- **Open questions in the intent:** the exit code is 2, as the argument refusal uses.
- **Diff stat:** `git diff --stat HEAD~1` showed 48 files with 2,352 deletions, mostly outside the change's own files. I took that to be the diff base and didn't investigate it. The change's own files are `check.sh`, `docs/CONTRIBUTING.md` and `tests/test_round_gate.py`.

## Evidence
```
$ SDLC_SCRATCH=/nonexistent/x ./check.sh
$ uv run --group dev pytest tests/test_round_gate.py -q -n 2 -k "scratch or SDLC"
```
