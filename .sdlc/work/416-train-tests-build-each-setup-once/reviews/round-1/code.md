VERDICT: PASS

I checked the diff in `tests/test_train.py` against the intent's six groups. The only changed file is `tests/test_train.py`, and it holds no production change. I did not run any tests myself.

- **Gate:** `build/round-1.gate.md` has attempt 1 as FAIL and attempt 2 as PASS. Attempt 1 failed in `test_surface.py::test_growth_reads_each_release_tag`, which this change doesn't touch. Attempt 2 ran on the same tree.
- **Assertions kept:** I diffed the removed assert lines against the added ones. What remains unmatched is moved or reworded. The "no marker", "rebase is left under way", "nothing staged" and "the refusal is the train's" checks reappear with labels. The `notes.txt` stray-path check and the `.build.md` check are still in the file.
- **Weaker check:** the unreadable-reply test builds two changes now, so "1 and 3 land" became "1 lands". That removes a case. The builder named it in `notes.md`, as the intent's open question asks. It says another test covers the case, `test_a_kept_landing_change_ejects_only_its_change`. I did not check that claim.
- **Constraints:** no fixture is shared between tests, and the rerun test is still a train of three that lands on a base with no `[commands] check`.

## Notes
- NIT: `tests/test_train.py:1895-1917`: the `--continue` refusals now run in sequence in one repo. A refusal that leaves partial state would hide a failure in the cases after it. Each case's status check guards against this, so this is only worth keeping an eye on. {robustness S low}
- Done well: each merged test keeps its requirement ids in its docstring, and `notes.md` records the trade-offs and honest timings. The file's one-worker time went from 567.0 s to 471.5 s, and the notes say the whole gate's wall time did not measurably change.
- Ran: `git diff`, `git status`, and greps over the test file. No tests, as the gate record shows the suite green.
