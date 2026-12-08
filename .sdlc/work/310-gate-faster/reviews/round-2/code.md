VERDICT: PASS

## Notes

- NIT: [correctness] plugins/factory/scripts/factory.py:509: `_GIT_MEMO` is one process-wide global and autopilot runs steps in threads. I found no `load_config()` call in those workers, but one added later could race between the `is not None` check and the dict access. A thread-local, or a line in `git_memo()`'s docstring, would cover it {robustness S low}

**Kept changes: all three are done**
- `test_train_run_ejects_a_gate_fault_and_lands_the_rest` now makes the first change the faulty one and asserts that the second re-stacks and lands. The added `_move(root, 1)` gives the ejection something to undo, and `HEAD^ == base` still checks the pre-train commit.
- `test_train_run_stops_at_a_kept_change_and_resumes` now keeps a change in the first one. After the person's `--eject`, the resumed run lands the second.
- `test_the_memo_never_keeps_a_working_tree_or_index_read` is `portable`. It reads everything the finding listed inside one memo, and changes the tree and index with the test's own git.

**The handed-over nit is done:** `_git_class()` now passes `:`-prefixed arguments through for `rev-parse` and `cat-file` as well as `show`, and the new test covers all three.

**Done well:** `test_a_run_of_sdlc_empties_the_memo` also pins the `_git_forget()` call in `_sdlc()`. It first asserts that the memo still holds the old tip, so the final assertion can't pass vacuously.

**Still open:** R8's 15-second line is unproven, and D4 leaves it to the `Slow train tests` check on a quiet machine.

**What I ran**
- I read the round 2 gate record (`build/round-2.gate.md`, PASS) and did not run the gate.
- I ran three named tests in the foreground (`never_keeps_a_working_tree`, `run_of_sdlc_empties` and `git_write_empties`), and all three passed.
- I did not rerun the two reworked loop tests; I checked them by reading the diff.
- I grepped the factory scripts for thread use.
