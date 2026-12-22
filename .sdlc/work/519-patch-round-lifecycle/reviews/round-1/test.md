VERDICT: PASS

## Notes

R1–R13 each have a test that would fail without the change. R14 is the gate's record, and R15 is covered by `checks.md`. I found no test that can't fail.

- NIT: tests/test_patch_round.py:478: no test stops the second round on its own review changes and then expects both rounds' lines. Restoring the old `break` after the first round with review changes in `patch_kept()` would still pass both new tests, since round 2 there stops on a red gate with no review. Add a case where rounds 1 and 2 each stop with a `- CHANGE:` and the third ask holds both {tests S med}
- NIT: tests/test_patch_lifecycle.py:221: `test_every_reader_says_what_its_cell_does` asks all nine readers of one fixture, and `_gate` and `_agent` can write records before `needs_of`, `column` and the later readers read it. Those cells therefore depend on the table's order; give the two writing readers their own fixture, or ask them last {tests S low}

**Well covered**
- **R1 and R2:** the running signal, its place ahead of the other two `unbuilt` signals, the question's words, and `auto` refusing while writing nothing.
- **R3:** the walk through running, stopped and done.
- **R5:** unreviewed, reviewed and amended rounds, an ignored path, and an unreadable ask record.
- **R7 and R8:** every state, the board and `status` compared, and a change shipped by hand left alone.
- **R9–R13:** the table, the finder and the missing-cell check are each shown to catch a sample.

**Checks** (read, not run)
- `The docs name a running patch round`: I expect it to pass. It greps for new wording with each file's lines joined, so it would fail without the doc edits, a rewrap won't break it, and it leaves the tree unchanged.

**The run**
- **Gate:** `build/round-1.gate.md` says `GATE: PASS`, `Command: ./check.sh --round`, `Scope: round`, `Exit: 0`. The output it keeps is only the plugin validation's last 80 lines, so it gives me no test count.
- **Named tests:** I ran `uv run --group dev pytest -q -p no:cacheprovider` on `tests/test_patch_lifecycle.py` and these, with 20 passed in 15.69s:
  - `tests/test_land.py::test_a_put_back_changes_unreviewed_patch_is_a_signal`
  - `tests/test_land.py::test_a_running_patch_round_is_a_wait_at_the_landing`
  - `tests/test_land.py::test_auto_never_lands_a_change_being_patched`
  - `tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change`
  - `tests/test_patch_round.py::test_a_kept_line_is_offered_until_a_done_round_names_it`
  - `tests/test_patch_round.py::test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them`
  - `tests/test_board.py::test_a_put_back_changes_landing_line_follows_its_patch_round`
