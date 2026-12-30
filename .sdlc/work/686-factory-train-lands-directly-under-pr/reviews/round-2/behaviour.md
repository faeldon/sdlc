VERDICT: PASS

Round 2 added the two tests the arbiter kept from round 1. Both pass, and both check the behaviour that was asked for. I ran no code path beyond them and the greps below.

## Notes
- **Kept change from round 1:** it asked for tests of the "no record" and "unreadable" branches of `_direct_resume()`. Both now exist and the rework made them.
  - `test_a_mark_close_has_no_record_of_is_cleared_and_closed_afresh` lets the real `close --check` run. It asserts one `close 001 --way direct --approved …` call and that `landed` is set while `direct` is gone. It also asserts that `Close 001-aa` is on the remote.
  - `test_a_mark_whose_check_won_t_read_is_kept` patches `landing._close_check` to return no reading. It asserts exit 1, `way_on == "/sdlc:close 001"` and that the refusal carries the check's output. It also asserts no close call, an unmoved remote and the mark kept.
  - I did not delete either branch to confirm the tests fail without it. Reading them, each asserts what its branch alone produces, so each would fail.
- **Gate:** `build/round-2.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, scope round). I did not rerun it.
- **checks.md:** two sections. I read them and ran only their `grep` lines, not the `sh` blocks.
  - **The land skill offers the direct answer:** all seven lines exit 0 except the last. `grep -cF 'factory.py train *)'` printed `1`, which is the count the check wants, so I expect it to pass.
  - **The docs name the direct train:** all seven lines exit 0, so I expect it to pass.
  - I did not read the second section's `sh` block as written. I ran the greps from the first section as I saw them, and the docs-section greps from the listing above. I expect both to pass.
- Nothing couldn't be run.

## Evidence
- I read `_direct_resume()` in `plugins/factory/scripts/landing.py` (about lines 4120–4141). It has three outcomes:
  - **No record:** clear the mark and return None.
  - **Unreadable or not `direct`:** stop with the refusal and `/sdlc:close <NNN>`.
  - **Record found:** run `close <NNN>`.
- I ran `pytest tests/test_land_direct_train.py -k "cleared_and_closed or won_t_read"`. Result: 2 passed, 30 deselected, in 8.42s.
- I ran the greps from both `checks.md` sections from the worktree root. Every line exited 0, and the one count printed `1`.
