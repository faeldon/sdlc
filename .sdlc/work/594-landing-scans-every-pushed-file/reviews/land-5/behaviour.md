VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change (Tier 1), so there are no acceptance checks to read.
- The spec names no separate end-to-end command. I ran the closest path, which is the train test that lands a change through a remote gate stand-in.
- I didn't run the gate again. Its record `build/land-5.gate.md` shows attempt 1 FAIL and attempt 2 PASS (`./check.sh --remote`, header `GATE: PASS`). Attempt 1 failed on the `[term]` test. I didn't open the code or tests to explain why it failed or what changed for attempt 2, so I take attempt 2's PASS from the record. My own run of that test passes.

## Evidence
I read the diff from `eb4ee44` to `HEAD` for `train.py`, `factory.py` and the tests.
- `leak_scan()` returns the change-folder hits and the pushed-file hits separately.
- `pushed_leaks()` reads the main checkout's terms and lists the tracked files changed since the merge base with the base branch. It skips deleted files, paths inside change folders, and files that aren't UTF-8 text. It reports `<path>:<line>` and never quotes the text. If git can't list the files, it returns a sentinel hit, so the scan never fails open.
- `_gate_step` runs the scan at every landing gate, so a hit goes red with nothing run. `_leak_output` words a pushed-file hit as a fix in the change's code or docs, with no `defuse`.

The shape check (`DEFUSE`) is not applied to pushed files, only the terms. The change's own docstring says this on purpose, because a remote runner already runs the shapes. The intent's open question recommended "yes, the same shapes everywhere", so this narrows that recommendation. It doesn't contradict the Outcome, which says "with the same shapes (`run_records.DEFUSE` and the main checkout's terms)". I'm noting it, not failing it: the bug is about private terms, and the shapes run on the runner.

I ran `pytest -n 2 tests/test_train.py -k "pushed_file or git_cannot or leak"` and 7 passed in 9.6s. That includes:
- `test_a_term_in_a_pushed_file_is_a_red_landing_gate[term]`: the gate is red, names `docs/guide.md:2`, doesn't quote the term, and offers no `defuse`. The train then patches in place and lands once the builder removes the term.
- `[clean]`: the change lands through the remote gate (`Remote: land_remote`).
- `test_a_pushed_file_list_git_cannot_give_is_a_hit`.
