VERDICT: PASS

## Notes

Both kept changes and the nit are done, all in `tests/`.

- **Forgets after a `Popen` child (kept change):** done. `test_every_child_process_empties_the_memo` now requires a `_git_forget()` after every `subprocess.Popen`, and one as the statement right after each `_stop(...)`. The three `Popen` sites are `_serve`, `run_probe` and `_run_group`. From the line order, removing the after-end forget at any of them, or after `shots`' `_stop(proc)`, turns the test red.
- **Sleep nit:** done. Each `time.sleep` must now have `_git_forget()` as the very next statement.
- **R2 behaviour and R6 exception path:** `test_a_read_after_a_popen_child_ends_is_gits` covers `_run_group()` and `run_probe()` with a stand-in child that moves `HEAD`. `test_an_in_process_step_that_raises_still_empties_the_parents_memo` would fail if the restore moved out of `_as_a_child()`'s `finally`.

**Done well:** the stand-in child reads `HEAD` under the parent's memo before it moves it, so the test really holds a stale answer that only the after-end forget can clear.

**What I ran**
- `uv run --group dev pytest -q tests/test_git_reads.py`: 9 passed.
- I ran neither the gate nor the whole suite. `build/round-2.gate.md` (`./round-check.sh`, `Scope: round`) records PASS.
- I didn't remove any forget to watch a test go red, because this review is read-only. That rests on reading the code, and on the builder's report that it did so.
