VERDICT: CHANGES

- CHANGE: tests/test_train.py:1392: The `@needs_uv` that guarded `test_a_train_holding_an_unmade_fix_stops_and_carries_it` (the 456 R21 test) now sits above the new helper `_landed_unfinished`, because the new code was inserted between the decorator and its test. The 456 test lost its skip guard, and the decorator now marks a function that isn't a test. Move `@needs_uv` back directly above the 456 test's `@pytest.mark.parametrize`. Also add it to the new tests that run `uv` through `drive_train`, `cmd_land_close` or `_begin` (`test_a_landed_change_with_its_worktree_standing_is_finished_first`, `test_a_finish_asked_for_another_deploy_stops_before_close`, `test_stop_leaves_a_landed_unfinished_change_and_names_it`), as their neighbours have it.

## Notes
- **Gate:** `build/round-1.gate.md` reads `GATE: PASS`, scope round, exit 0, from `./check.sh --round --remote`. I ran no tests myself.
- **Coverage by requirement:**
  - R1, R3 and R6 are in `test_train.py`. R1 is parametrized over one and three members, and the three-member case checks the train's order and a proposed member.
  - R2 has the three landing ways: local in `test_train_loop.py`, direct in `test_land_direct_train.py` and pull request in `test_land_pr.py`. Each asserts one push, the held entry filed once, the worktree and branch gone, and the record removed.
  - R4 and R5 are in `test_land_direct_train.py`. They check the stop's wording and `way_on`, that the worktree's HEAD and status are unchanged, and that nothing is filed or posted twice.
  - R7, R13 and R14 are in `test_land_pr.py`.
  - R8 is in `test_status.py`, for each way of landing with and without a train.
  - R9 to R12 are in `test_archive.py`, `test_direct_landing.py` and `test_register_github.py`. The filed-issue case covers R11.
- **Checks:** `checks.md` has one section, `The docs say a landing finishes its closes` (R15). It greps short whitespace-tolerant phrases with `-z`, so a rewrap won't break it, and it leaves the tree unchanged. I expect it to pass. I did not run it.
- **R10:** it is covered by the existing `test_an_issue_already_closed_reads_as_archived`, which the spec says stays unchanged. That is acceptable.
- **Agent-reply readers:** the change adds none.
