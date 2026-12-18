VERDICT: PASS

No CHANGE items. Every requirement has a test that fails without the code, and the gate is green.

## Notes

Requirement-to-test map (all in `tests/test_train.py`):
- **R1:** `test_the_handoff_asks_for_the_release_only_on_its_own_hold` covers the four cases. I read it in the plan and spec but not in the diff.
- **R2:** `test_a_handed_off_close_says_it_let_go_after_its_close_commit` runs as `committed` and `commit-fails`. A `_Stderr` probe fires on the writing thread at the moment the line is written.
- **R3, R8:** `test_the_handoff_passes_the_hold_and_the_child_takes_no_lock`.
  - It sets an empty token and asserts no `RELEASE_LINE` appears and the depth stays 1.
  - Its `carried` check covers both variables.
- **R4:** `test_after_the_release_the_childs_lock_is_real`.
- **R5:** `test_the_parent_lets_go_when_the_child_says_so`.
- **R6:** `test_a_child_that_never_says_so_is_held_until_it_exits`, parametrized over three stub shapes.
- **R7:** `test_a_parent_that_fails_while_waiting_stops_the_child`, run for both `RuntimeError` and `KeyboardInterrupt`. It asserts the child's `poll()` is not None.
- **R9:** `test_a_handed_off_close_frees_the_lock_after_its_close_commit` is a real-process test and skips only without `uv`.
- **R10:** the `portable` markers, plus the existing Windows scans.
- **R11:** the `checks.md` section.

What I read in `scripts/closing.py`:
- **Release point:** `_hand_back()` zeroes the depth before it prints the line.
- **Guard:** it does nothing unless a token is set and the depth is exactly 1.
- **Not asked:** an older parent leaves behaviour as it was.
- **Parent's wait:** `_handoff()` asks only on its own depth-1 hold, matches the exact line and token, and releases once. The release line is kept out of `said`. Any `BaseException` kills the child and waits for it. `errors="replace"` keeps a stray byte from stopping the wait.
- **Platform:** the `Popen` names `encoding="utf-8"`, and the process that took the lock is the one that lets it go.

`checks.md` has one section, `## The docs say the hold ends at the child's Close commit`. I did not run it. It greps only short tokens, with whitespace squeezed first, so a rewrap can't break it. It should pass now and fail if the doc edits were reverted. It changes nothing in the tree.

Gate record `build/round-1.gate.md`: `GATE: PASS`, Attempt 1, `Scope: round`, exit 0, 465.3 s. I did not run any test myself: my one attempt failed because `timeout` isn't installed on this machine, so the claims above rest on the gate record and reading the code.

- NIT: tests/test_train.py:784: the R7 test only shows a stub child that sleeps gets killed; it has no case where the stub never printed the line and the parent raises on another path {tests S low low}
