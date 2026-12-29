VERDICT: PASS

Both end-to-end commands ran and printed what the spec expects. The gate records are green, and I expect both acceptance checks to pass.

## Notes
- **Gate:** `build/round-1.gate.md` is PASS. `build/land-1.gate.md` is PASS on attempt 2 (`./check.sh --remote`). Attempt 1, the local `./check.sh`, failed on a Playwright timeout waiting for `#col-needs-you`. Its fallback line says the remote gate's budget was spent, and the landing gate then passed remotely. That is the script's record and I did not rerun it.
- **checks.md, "No new cache, no closing edit, no test lost":** I expect it to pass.
  - The diff against the rebase base touches nothing in `tests/in_process.py`, `scripts/closing.py` or `plugins/factory/`.
  - No added line in `sdlc.py` or `board.py` binds a module-level name to an empty container (0 matches).
  - No `def test_` line was removed from `tests/`.
  - `build/land-accept.md` also records this check passing in attempts 2 and 3.
- **checks.md, "The train's bound fell":** I expect it to pass. `TRAIN_GIT_BOUND = 494` in `tests/test_train.py`, below 547. `land-accept.md` records it passing too.
- I did not run either check. I only read them, and tested the same conditions with separate commands.

## Evidence
- **Preflight:** `sdlc.py preflight 671` run from the worktree printed the full JSON report for the change, with the same parts as before: `undone`, `nits`, `closes`, `checks` and the rest. A first attempt with the folder path in place of the id printed "no change matching", which is how preflight takes its argument, so I ran it again with the id.
- **Status:** `sdlc.py status` ran in the worktree and printed its sections: 3 open of 4 total, the factory enabled, and a Building: 3 section.
- **Tests:** I ran `tests/test_git_reads.py`, `tests/test_preflight.py` and `tests/test_folder_ignores.py` with `-n` set to my CPU share. All 144 passed in 15 seconds. These include the new git-process count pins and the no-merge-base preflight test.
- **Check conditions:** the `git diff --stat` on the closing and factory paths printed nothing. The added-container grep counted 0. The removed-test grep printed no names.
