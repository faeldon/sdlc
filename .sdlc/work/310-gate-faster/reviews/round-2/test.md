VERDICT: PASS

## Notes

All three changes kept from round 1 are done:
- **Gate-fault ejection:** `test_train_run_ejects_a_gate_fault_and_lands_the_rest` now makes the first change the faulty one. It asserts that this change is ejected with cause `gate`, and that the second is re-stacked and lands.
- **Kept change and resume:** `test_train_run_stops_at_a_kept_change_and_resumes` now has the reviewer keep a change in the first one. After `--eject`, the resumed `train --run` lands the second.
- **Working-tree and index reads:** `test_the_memo_never_keeps_a_working_tree_or_index_read` is `portable` and changes the tree and index with the test's own `_git`. It also covers `:<path>` through `show`, `rev-parse` and `cat-file`, which matches the `_git_class()` fix.

The `_sdlc()` nit handed to the builder is done too, in `test_a_run_of_sdlc_empties_the_memo`. Its first assertion shows the memo still holds the old tip before `_sdlc()` runs, so the test would fail without `_git_forget()`.

The three round-1 nits are still true:
- NIT: tests/test_train.py: `test_a_driven_train_reads_git_within_its_bound` passes with a count of 0 if the driver stops reaching the wrapped `cmd_train`; also assert `spans` is non-empty and `counted > 0` {tests S low}
- NIT: tests/test_train.py: no test covers `git_memo()` being cleared when its body raises (the spec's Design names this), or `load_config()` reading the base file once a call (D2) {tests S low}
- NIT: .sdlc/work/310-gate-faster/checks.md: `Removed tests are accounted for` and `Nothing newly skipped` diff from `git merge-base main HEAD`, so a change stacked in a train would also be judged on the changes below it; diffing the change's own commit and tree would avoid that {robustness S low}

**Checks in `checks.md`** (read, not run; the rework didn't need any of them changed):

| Check | What I expect |
|---|---|
| `Slow train tests` | Can fail. Whether it passes depends on machine load (D4, and the builder's PERSON line for R8). |
| `Removed tests are accounted for` | Passes and can fail, subject to the third nit. |
| `Cited tests still exist` | Passes and can fail. |
| `Drifted files reviewed` | Passes and can fail. |
| `Nothing newly skipped` | Passes and can fail, subject to the third nit. |
| `Gate time recorded` | Passes and can fail. |

**The run:** `build/round-2.gate.md` records `GATE: PASS`, exit 0, 309.0 s, tree unchanged. The part of its output that I saw or searched shows no pytest test count.

I ran `uv run --quiet --group dev pytest -q -n 4 -p no:cacheprovider` on the two reworked loop tests, the working-tree/index test and the `_sdlc` memo test: 4 passed.
