VERDICT: PASS

I read the diff and the gate record. I did not run any tests myself, since the gate's record is the suite's result for this round.

## Notes

**Gate:** `build/round-1.gate.md` records `GATE: PASS` for `./check.sh --round --remote` (Scope: round, exit 0).

**Requirement to test mapping:**
- **A file added after a round stopped is refused by name.** `test_a_file_added_after_a_round_ended_unfinished_is_refused` runs for a person's stop, a train's stop and a round set aside. It asserts the exact refusal wording. It fails on the old code, which counted every file not in the ask record as the round's own.
- **What a stopped round wrote still lands.** `test_a_file_an_earlier_patch_round_wrote_lands` now covers `stop`, `train-stop` and `aside`. For `aside` it removes the file and puts it back by hand, so the test needs the tree named in the aside record to prove the round wrote it.
- **A round with no snapshot is refused by name.** `test_a_stopped_round_with_no_snapshot_wrote_nothing` deletes the snapshot and checks that `made.txt` is refused.
- **A stop's snapshot changes nothing else.** `test_a_stopped_rounds_snapshot_makes_it_no_done_round` checks four things. The snapshot is vouched and holds the file. `patch_state` still reads `stopped`. `done_patches` is empty. `patch_snapshot` is None.
- **A stop with no base branch is still recorded.** `test_a_stop_with_no_base_branch_is_recorded_alone` covers this.
- **`costs.jsonl` is parsed in one place.** `test_the_costs_file_is_parsed_in_one_place` fails on old code because `parse_costs` doesn't exist.
  - It stubs `parse_costs` in both modules and checks that `cost()` and `costs_of()` take their figures from it.
  - It also pins the parsed totals, unknown-line counts and row order, which show both callers give the figures they gave before.
  - The existing `test_the_cost_is_summed_as_the_factory_sums_it` and the byte-decode test still cover the callers.
- **One comment order.** `test_newest_and_view_order_comments_alike` fails on old code because `_comment_order` doesn't exist. It puts ids and dates in disagreement and checks the order, including a comment with no id. `test_stopped_notes_are_posted_over_older_ones` was given a real older date so it fits the new order.
- **`issue()` docstring.** The docstring is updated, and no test pins it. That is fine for a docstring.

**Checks:** this Tier 1 change has no `checks.md`.

**Reader of an agent's reply:** none added. The code reads the change's own vouched records, not free agent text.

- NIT: tests/test_board.py:380: the costs test stubs `parse_costs` and asserts the stubbed values come back. That proves `cost()` and `costs_of()` call the shared parser, but not that each adds its own figure correctly. The older sum tests cover that, so no gap. {tests S low}
