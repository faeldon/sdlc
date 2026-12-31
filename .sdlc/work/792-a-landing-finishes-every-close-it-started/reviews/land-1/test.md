VERDICT: PASS

The landing resolved one conflict, in `tests/test_stage_lifecycle.py`, and the resolution is sound.

- **The merged line:** the `shipped` entry of `NAMES` now reads `board.state closing._close_here factory._commit_failed landing._landed_put_back run_records.landed_tip sdlc._shipped`. It keeps 789's rename of `unmade_edits` to `_landed_put_back` and adds 792's `closing._close_here`. Both functions exist: `_landed_put_back` is at `landing.py:3958`, and `unmade_edits` is still defined at line 3975. The list names only the functions that ask just whether the stage is `shipped`, and the whole suite is green, so leaving `unmade_edits` out is consistent with the code.
- **The gate:** `build/land-1.gate.md` shows PASS, exit 0, for `./check.sh --remote`. That is the whole suite on the rebased tree.
- **The tests:** the change's tests for R1–R14 were reviewed in rounds 1 and 2 and passed. The rebase's only conflict was that one list, so none of them changed. The `tests/test_stage_lifecycle.py` diff against the rebase point is just this list.
- **`checks.md`:** the one check (R15, `## The docs say a landing finishes its closes`) is prose greps with `set -e`. It reads the three doc files and writes nothing. It would fail if its sentences were removed. I did not run it. I expect it to exit 0 against the current docs, and `build/land-accept.md` is the landing's own run of it.
- **My own runs:** I ran no tests. I only read the diff, the gate record and the builder's evidence.

## Notes
- I did not re-map R2–R15 to their tests this round. The rebase touched none of them, and the earlier rounds covered that.
