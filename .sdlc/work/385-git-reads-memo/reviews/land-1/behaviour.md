VERDICT: PASS

On the rebased tree, the changed commands print what the base commands print and start no more git processes. The spec's named tests pass.

## Notes

**End-to-end**
- I compared the scripts at `475228b5` with this change's in a scratch repo with three change worktrees, one stopped mid-rebase. Each command exited the same on both sides, with the same output once the plugin's path was normalised.

| Command | Git processes, base → change |
|---|---|
| `factory.py config` | 4 → 4 |
| `factory.py verdicts 001` | 25 → 17 |
| `factory.py verdicts 003` | 26 → 17 |
| `sdlc.py config` | 4 → 4 |
| `sdlc.py status` | 43 → 31 |
| `sdlc.py status --json` | 11 → 8 |
| `sdlc.py vet` | 9 → 6 |
| `sdlc.py next` | 9 → 6 |

- The "Problems" rows in that run's final `status` come from my hand-written fixture intents, not from the change.
- The 16 tests in the named run passed. That run covers the new git-read tests, the loop, child-process and memo tests, the driven-train bound and the module-cache reset test.
- `test_the_step_memos_change_no_step` took 12.00 s alone, above the intent's under-10 s target. `decisions.md` D4 already records this, so I don't raise it again.
- The landing gate record, `build/land-1.gate.md`, is green (`./check.sh`, exit 0, 745 s). It is the suite's result for this round.
- I did not rerun the whole-suite process count or wall time, which the spec leaves to the person. `notes.md` records 274,170 → 231,968 processes and 695 s → 647 s.

**checks.md**
- `## The measurements are recorded`: I expect exit 0 with the tree unchanged. The `## Measurements` section of `notes.md` has all three lines, each with a before and an after figure in the shape the patterns ask for. I did not run it.

**The comparison script**
- `compare.sh` is in my scratch directory. It puts a git shim first on `PATH` that logs one line per call. It runs each command once from a `git archive` copy of the base scripts and once from the worktree's.

## Evidence

$ sh <tmp>/tmp.mtKE1VYzOv/compare.sh <tmp>/tmp.mtKE1VYzOv <path-to-clone>/.claude/worktrees/385-git-reads-memo
$ cd <path-to-clone>/.claude/worktrees/385-git-reads-memo && uv run --group dev pytest -q -p no:cacheprovider tests/test_git_reads.py tests/test_train.py::test_the_loops_run_with_no_memo tests/test_train.py::test_a_read_after_a_child_is_gits tests/test_autopilot.py::test_the_autopilot_loop_runs_with_no_memo tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call tests/test_train.py::test_a_driven_train_of_two_starts_few_git_processes tests/test_train.py::test_the_memo_changes_no_reading tests/test_land.py::test_every_module_cache_is_reset_or_named
$ cd <path-to-clone>/.claude/worktrees/385-git-reads-memo && uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_the_step_memos_change_no_step --durations=1
