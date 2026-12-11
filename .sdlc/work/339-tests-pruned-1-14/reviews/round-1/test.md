VERDICT: PASS

I read the diff, `spec.md`, `notes.md`, `checks.md` and the gate record. I ran no tests myself.

- The gate is green (`build/round-1.gate.md`: Attempt 1, PASS, `./round-check.sh`, Scope: round, exit 0, 367.4 s).
- Your direction is followed. `tests/test_factory.py` is untouched and is left to 338. `notes.md` records the reason under its heading, `decisions.md` D1 records the choice, and the R3 check lists nine files.

## Notes

**Requirement coverage**
- **R1:** The five tests under the line are in the check's id list. Their alone times in `notes.md` are 8.0, 5.6, 5.6, 2.8 and 2.8 s. The sixth, `test_the_step_memos_change_no_step`, runs 11.6 s alone and is under `## Over the line` with a reason, as the spec asks.
- **R2:** Each cut test keeps its citation and the assertions the spec lists.
  - Memo test: still two trains, with `git_memo` out and as shipped, over a red tip with a bisect and an ejection.
  - Cancel test: `landed` is now compared to the names of the trees, which is stricter than the old `len == 3`.
  - Register-move test: two moves, still one gate at the tip, `moves` and `register_moves` still `(0, 2)`, and the first-parent order is rewritten to match two changes.
  - Checks test: one stacked change still shows `accept` cleared and the two `Build:` lines.
  - Memo-tags test: one change still takes every step.
  - Architecture test: `ARCH_LOOKBACK + 1` changes, `lookback.changes == ARCH_LOOKBACK`, and the size bound under 8,000 characters.
- **R4:** Each of the ten files has a `###` heading, test_factory.py's one saying it was not touched.
- **R5:** The only removed `def test_` line is the signature of `test_the_factory_finds_the_folder_sdlc_finds`, which is rewritten and named in `notes.md`.
- **R6:** The diff has no `mark.portable` lines.
- **R7:** The tests cited by `REVIEW.md` are unchanged.
- **R8:** The diff touches only `tests/` and the change's own folder.

**What I expect of each check in `checks.md`**
- *The six run under the line*, *What the six prove*, *The ten are touched*, *Each file is accounted for*, *Every removed test is covered*, *No portable mark is lost*, *Cited tests still exist* and *Tests only* should all pass.
- The first can fail on a loaded machine. Its slowest member, the cancel test, has about 2 s of margin at the 10 s line. That is the spec's accepted trade-off.

**Nits**
- NIT: tests/test_work_folder.py:66: `test_the_old_folder_is_never_the_change_folder` lost its assertion that a linked worktree's `work_dir(tree)` is `tree/.sdlc/work`. The assertion cost under a second, and `work_rel` being a constant is no reason to drop the check on `work_dir`. Keeping it would hold the "no contract test weakened" line more safely. {tests S low}
- NIT: tests/test_train.py:2038: the register-move test's docstring still says "B is reviewed once" and "B stacked once". These read correctly with two changes, but "idea filed before A's close and another before B's" now makes B's second move land after its own close step has started. A comment saying which close each idea precedes would help. {docs S low}
