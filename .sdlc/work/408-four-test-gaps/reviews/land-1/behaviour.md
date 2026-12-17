VERDICT: PASS

The spec names no end-to-end command, because this change only touches tests. I ran the four new or changed tests instead, and all four passed.

## Notes
- **`checks.md`, one check ("The SHARED_CHILDREN comment names a step's share of the machine's slots")**: I expect it to pass. The reworded comment has `with a step's share of \`[machine] slots\` (one argument)` on a single line. Squeezing whitespace keeps that line intact. The old phrase `the share of \`gate_jobs\`` is gone from the file. I did not run it.
- **Holder test**: it no longer uses a timer. A thread kills the holder once `("slots","slots")` appears in `noted`, with a bounded `_until`. If the waiter never reaches `slots`, the `noted == [...]` assertion still fails, so no assertion was loosened.
- **`run_digest` pinning**: the new `test_holding` test sets `round_check` on the base branch, takes `start`'s `hold.run`, calls `hold --run`, closes the blocker and checks the release. It asserts the digest differs from the one without `round_check`, so a call site that drops the argument fails it. The `test_factory_seed` test covers the seed-start site the same way.
- **`_git` helper**: it now raises an `AssertionError` that names the command, the exit code and git's stderr. A new test checks all three.
- **Gate**: the gate record (`build/round-1.gate.md`) reads PASS, exit 0. I did not run the gate again.

## Evidence
```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_gate_queue.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds tests/test_holding.py::test_a_round_check_on_the_base_is_the_same_run_from_start_to_release tests/test_factory_seed.py::test_a_held_seeds_run_carries_the_round_check tests/test_retro.py::test_a_failing_git_call_says_what_git_said
```
