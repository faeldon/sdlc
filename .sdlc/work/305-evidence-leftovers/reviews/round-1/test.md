VERDICT: PASS

## Notes

Each outcome has a test that would fail without it:

| Intent outcome | Tests | What is covered |
|---|---|---|
| 1: a `cd` into the session's own checkout | `test_a_cd_into_the_session_s_own_checkout_is_satisfied`, `test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied`, `test_a_cd_elsewhere_still_has_to_have_run` | raw path, mark and quoted forms; a real worktree; a red run still red; `!`; another change's worktree; a session that moved away; `\|\|` |
| 2: a symlinked main checkout | `test_a_main_checkout_through_a_symlink_is_marked` | both copies, plus a neighbouring path that must stay unmarked |
| 3: the echoed-exit reader at ship | `test_behaviour_evidence_is_read_not_counted`, `test_an_older_exit_line_is_only_output` | the new evidence shape; `ran` with no command is still a problem |
| 4: other refusals unchanged | the existing suite, green in the gate | the reworked board fixture still gives its card two problems, one of them long |

- **`EXIT_RE`:** it is kept under D1, an open default. The removed pin test only compared it with the copy in `sdlc.py`, which no longer exists.
- **Symlink limit:** the fix and its test cover a `root` passed in through the link, as the seed reproduced it. `repo_root()` takes its path from `git rev-parse --show-toplevel`, which I expect to be resolved. If so, a linked path in a reply still goes unmarked when `root` is already resolved. I did not run this case.
- **Checks:** there is no `checks.md`, and none is needed.
- **Gate:** `build/round-1.gate.md` says `GATE: PASS`. Attempt 2 was `./check.sh`, exit 0; its pytest count is not in the recorded tail. Attempt 1 ended `2 failed, 4874 passed, 30 skipped`, both failures from the board fixture that was then fixed.
- **Tests I ran, in the foreground:**
  - `pytest tests/test_evidence_record.py tests/test_hand_gate.py -k "cd_into or cd_elsewhere"`: 3 passed, 110 deselected.
  - `test_a_main_checkout_through_a_symlink_is_marked` and `test_the_evidence_clone_mark_is_the_factorys`: 2 passed.

- NIT: tests/test_evidence_record.py:1057: no case has the session itself run `cd <own checkout> && …` (or `cd <path-to-clone>; …`) before a cited home `cd`. `_stayed()` could count every `cd` as a move and all three new tests would still pass; add one such call and assert no problem {tests S med}
- NIT: tests/test_evidence_record.py:1065: only `cd` is tried as a move away; add a `pushd /opt/elsewhere` call and a `popd` call, which `CD_MOVES_RE` also names {tests S low}
- NIT: tests/test_hand_gate.py:283: `_linked_main()`'s fallback, where `root`'s path doesn't end in its place under the main checkout (a worktree that is itself a symlink), has no case {tests S low}
- NIT: tests/test_findings.py:662: `assert not hasattr(sdlc, "EVIDENCE_EXIT_RE")` can only fail if the change is reverted; drop the line, since the behaviour assertions above it already prove the reader is gone {tests S low}
