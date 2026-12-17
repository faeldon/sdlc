VERDICT: PASS

## Notes

- **No `checks.md`.** The change folder has none, so there was no acceptance check to predict. This is Tier 1, so I compared the change with the Approach in `intent.md`.
- **Undo recorded before the move.** A far-behind change's pre-move commit and undo are in the train state before `fresh_branch()` runs. With the begin killed right after the move, the record is there, `--stop` shows it as `moved_undo`, and running it restores the original commit with the work carried (`test_a_begin_killed_after_a_move_leaves_its_undo`).
- **Put-back after a move.** A change whose commit before the move was its own landing commit goes back to that commit on `--stop` (`test_a_put_back_returns_a_moved_change_to_before_its_move`). A change committed only after its move stays on its landing commit, and no undo that would drop its work is offered (`test_a_stop_offers_no_undo_that_would_drop_a_landed_commit`). This matches D1, which is answered.
- **Base-ignored paths.** Ignored output written by the gate leaves the gate's tree compare unchanged, while an unignored write still fails it. An ignored file written after the build leaves `accept_build()`'s digest unchanged, while an unignored file still moves it (one test each).
- **Arbiter clause.** `arbiter.md` carries the same clause as the code reviewer's and approver's briefs, and `test_the_arbiter_counts_a_checks_md_proof` pins it in all three.
- **Suite.** I didn't run the whole suite or the gate. The gate record I read, `build/round-2.gate.md`, is a PASS of `./check.sh` with the tree unchanged. I ran only the six tests this change adds, and all passed.

## Evidence

```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit tests/test_land.py::test_the_accept_digest_leaves_out_what_the_base_ignores tests/test_factory_gate.py::test_a_gate_leaves_out_what_the_base_ignores tests/test_skills.py::test_the_arbiter_counts_a_checks_md_proof
```
