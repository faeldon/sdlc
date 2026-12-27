VERDICT: PASS

The landing changed one thing: it resolved a conflict in `tests/test_train.py` and set `TRAIN_GIT_BOUND = 546`. The test file has no conflict markers left. I ran `test_the_step_memos_change_no_step` and the fault tests, and all 11 passed. That includes the bound test at 546.

Two points on the gate record:
- This landing round has no `build/land-1.gate.md`. The latest gate record is `build/round-1.gate.md`: `./check.sh --round --remote`, scope `round`, exit 0, PASS. It predates the rebase, so I did not use it to vouch for the rebased tree.
- The landing's own gate runs the whole suite, so the rebased tree gets a full run there. I did not run the whole suite or `checks.md`, as instructed.

## Notes

- **Coverage.** My earlier round-1 review found a named test for each of R1–R24, and the landing doesn't change them. The bound change only loosens a git-process count by one, to the exact number the test's own comment asks for.
- **Landing resolution.**
  - The resolver's evidence shows the failing run at 545 ("546 git processes") and the green run at 546.
  - The bound is a ceiling, so it is a weak guard. It is still checked at the exact measured value, which is the intent.
  - As the resolver noted, 603, 617 or 618 may add git processes to the driven train, and the bound would then need another look.
- **`checks.md`.** I read these and did not run them. `build/land-accept.md` records all three as PASS in attempt 3, on the train's stacked build.
  - `marshal-goal`: collapses whitespace, then greps six short sentences in `marshal.md`. I expect it to pass, and to fail if a sentence is removed.
  - `marshal-docs`: collapses whitespace, then greps the README, Step 3, Step 4 and `resume.md` for the marshal's names. A rewrap won't break it.
  - `round-diffs-cite-d1`: checks the `_round_diffs()` docstring cites 581's D1 and no longer cites "(581 R15)". It fails on a revert.
- **Command run:** `pytest -q tests/test_train.py -k "step_memos_change_no_step or fault"`: 11 passed.
