VERDICT: PASS

This change has no user-facing command. Its end-to-end path is a faster in-process git read, so the spec checks it through tests. I ran the git-read tests and the train git-count tests, and all 37 passed. They cover a read after a write on the newly covered paths and the lowered git-count bounds for a driven train.

## Notes
- **`checks.md`, "Measurements recorded":** I expect it to pass. `notes.md` line 3 is exactly `## Measurements`. Lines 13 and 14 name `TRAIN_GIT_BOUND` and `STEP_GIT_BOUND`. I read the check and did not run it.
- **Gate:** `build/round-1.gate.md` records the round gate as PASS (`Scope: round`). I did not rerun it, or the whole suite.
- **Measured effect, from `notes.md`:** the driven-train bound drops from 588 to 559 and the steps bound from 175 to 156. I did not re-measure these.
- **Not measured apart:** `_base()`'s `rev-parse` count can't be read apart from the other `rev-parse` calls, as `notes.md` says. The share of that one call alone is unproven. I raise no CHANGE for it, since the spec leaves the suite-wide re-profile to the person.
- **Command form:** the command I ran is the named one with `SDLC_CPUS=2` set and no `| tail -8` pipe, as the instructions ask. The harness refused my first attempt at the check's grep because it was sent beside the test run. I reran it in a response of its own.

## Evidence
$ SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_git_reads.py tests/test_train.py -k "git"
$ grep -n '^## Measurements$\|TRAIN_GIT_BOUND\|STEP_GIT_BOUND' .sdlc/work/388-memo-reach/notes.md
