VERDICT: PASS

## Notes

All three kept changes and the sleep-check nit are done. I found nothing in the reworked file that the rework broke.

**Kept changes**
- **`Popen` forget, both findings:** `test_every_child_process_empties_the_memo` now requires a `_git_forget` call after the last `Popen` in each function that has one. It also requires a forget as the statement right after every `_stop()`. `test_a_read_after_a_popen_child_ends_is_gits` covers `_run_group()` and `run_probe()` by behaviour, and the AST rules cover `_serve()` and `shots()`.
- **Exception path:** `test_an_in_process_step_that_raises_still_empties_the_parents_memo` moves `HEAD`, raises, and asserts that the parent's memo is the same object and empty. Moving the restore in `_as_a_child()` out of its `finally` would fail it.
- **Sleep nit:** `_unfollowed({"time.sleep"})` now requires a forget right after each sleep, in the same block.

**Still true from round 1**
- NIT: tests/test_git_reads.py:215: the child-process check ignores order, so a forget placed only after `subprocess.run` in `run_step()` or `_claude()` passes, though R2 says before it starts; compare line numbers {tests S low}

**Checks**
- `checks.md`, `## The measurements are recorded`: unchanged by this rework. I did not run it.

**Run**
- The gate record `build/round-2.gate.md` shows PASS, exit 0, `Scope: round` (`./round-check.sh`), with the tree unchanged. Its last 80 lines hold only the plugin validation output, so I have no test count from it.
- I ran `uv run --group dev pytest -q tests/test_git_reads.py -k "popen_child or every_child or a_lock_or or raises_still"`: 4 passed, 5 deselected.
- I did not remove any forget to watch a test fail, since this review is read-only. The judgement that each new check can fail comes from reading the code, and the builder's report says it did the removals.
