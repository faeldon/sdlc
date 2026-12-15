- KEPT: code: C1: tests/test_git_reads.py:215: the AST check passes on a forget anywhere in the function, so R2's "a `Popen` child empties the memo again once it has ended" is unguarded. Require a forget after each `Popen`, and after `_stop(proc)` in `shots`
- KEPT: test: C2: tests/test_git_reads.py:215: no test would fail if the after-end forgets in `_run_group`, `run_probe`, `_serve` or `shots` were removed. Add one, the same gap as C1
- KEPT: test: C3: tests/test_git_reads.py:263: R6's "an exception included" has no test for the memo. Add a stood-in `main()` that moves `HEAD` and raises, then assert the parent's memo object is restored and empty

## Notes

- **What the code shows:** the after-end forgets are all present today, so this is a gap in the tests, not a live bug. `_run_group`, `run_probe`, `_serve` and `shots` each also forget before the child starts (`shots` before each shot command). `_forgets()` would therefore stay true with only the later call removed.
- **C1 and C2 are one gap:** one test change can answer both. C1's AST rule covers all four sites, including `Popen` calls added later. C2's behaviour test covers `_run_group` and `run_probe`.
- **For whoever writes C1's rule:** "a forget after the `Popen`" by line order is enough for the four sites today. It would not prove the forget runs after the child has ended.
- **C3:** the restore is correctly inside `_as_a_child`'s `finally`. The named R6 test never raises, and `tests/test_land.py` never mentions `_GIT_MEMO`. I saw from the docstring that `test_an_in_process_step_sees_the_loops_marker_and_leaves_no_state` covers a raising step for other process state.
- **What I ran:** only reads (`git status`, `git diff`, `grep`, `sed`, `cat`) and the gate record. I ran no tests and no mutations, since removing a call would mean editing a file. "Stays green with the call removed" rests on reading `_forgets()` and on a grep of `tests/` for `_GIT_MEMO`.
- **Gate:** `build/round-1.gate.md` records PASS, `Scope: round` (`./round-check.sh`), exit 0.
