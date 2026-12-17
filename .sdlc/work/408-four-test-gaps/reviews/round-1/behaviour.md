VERDICT: PASS

This change only touches tests. The spec names no end-to-end command, so I ran the four tests the change adds or edits. All four pass, and the diff matches each Outcome item:

- **Gate-queue holder:** the timed holder is gone. A releaser thread now waits until the waiter's ticket is noted as `slots`, then kills the holder. If the waiter never waits on `slots`, the `noted == [...]` assertion still fails, so nothing is loosened.
- **`run_digest()` argument:** `test_holding.py` sets `round_check` on the base branch, then runs `start`, `hold --run` and the release. It compares the digest against one built with and without the argument. `test_factory_seed.py` covers the seed-start call site the same way.
- **`_git` helper:** it now raises an `AssertionError` that names the command, the exit code and git's stderr. A new test checks the message for a failing `rev-parse`.
- **`SHARED_CHILDREN` comment:** it now says "a step's share of `[machine] slots`".

I did not rerun the full suite. The gate record `build/round-1.gate.md` for this round is `GATE: PASS` on `./check.sh`.

## Notes
- **checks.md, one check:** "The SHARED_CHILDREN comment names a step's share of the machine's slots". I expect it to pass. The whitespace-normalised text of `tests/test_modules.py` contains "with a step's share of `[machine] slots` (one argument)", and the old "the share of `gate_jobs`" no longer appears. My own `grep` and `grep -c` on the file confirmed both. I did not run the check's own command.
- Two earlier `git diff` and `ls` calls failed with exit 75 because the machine's slots stayed short. I reran the reads without them. I could not run the change's own `git diff main -- tests`. I read the working-tree diff against HEAD instead, and it is uncommitted.

## Evidence

```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py::test_a_failing_git_call_says_what_git_said tests/test_holding.py::test_a_round_check_on_the_base_is_the_same_run_from_start_to_release tests/test_factory_seed.py::test_a_held_seeds_run_carries_the_round_check tests/test_gate_queue.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds
```
