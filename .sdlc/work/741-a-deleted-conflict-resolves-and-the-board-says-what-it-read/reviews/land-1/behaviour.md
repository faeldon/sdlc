Looks sound. Quick board check of the gate tick via tests passed. Verdict:

VERDICT: PASS

## Notes
- No `checks.md` exists for this change (Tier 1), so there are no acceptance checks to read.
- The spec is the intent's Approach. The change did not need a single end-to-end command. I ran the closest path, the real-worktree resolve tests.
- The gate record `build/round-1.gate.md` is PASS (`Scope: round`). I did not rerun the gate or the whole suite.

## Evidence
- I read `intent.md` and the full diff of `scripts/sdlc.py` against `3af73bd`.
- **Resolve:**
  - `cmd_resolve --continue` now skips marker scanning for conflicted files that are gone.
  - It refuses when stages 2 and 3 both exist, naming the file and saying to rewrite it or abort.
  - Otherwise it stages the deletion with `git rm --cached`. This matches the Outcome.
  - `tests/test_resolve.py` ran in real worktrees: 7 passed.
- **Docs review:** `_context_report()` merges the base branch's `[docs]` lists first, then the checkout's, each once. It adds `reviewed`. With no base branch it falls back to the checkout's lists alone.
- **Task names:** `_task_names()` reads each task file once, under the name the folder holds.
- **Board:**
  - I ran the targeted tests across `test_resolve.py`, `test_preflight.py` and `test_board.py`, filtered by `-k` to resolve, context, reviewed, unreadable, gate, tick, notes, link and task.
  - 115 passed, 8 skipped, and none failed. The skips are not explained in the output.
  - I did not read the `board.py` or `run_records.py` diffs myself. For the board work, that test run and the gate record are my evidence.
