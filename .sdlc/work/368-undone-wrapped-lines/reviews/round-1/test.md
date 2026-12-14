VERDICT: CHANGES

- CHANGE: tests/test_land.py:3275: nothing tests that an `- UNDONE:` line in one pair of backticks now reads as the bare line. The intent's Approach asks for it, the `read_proposals()` docstring promises it, and dropping `factory.unwrapped()` from that reader would leave every new test passing. Add a case that writes the item as `` `- UNDONE: <note> → seed: Rename the flag` `` and asserts it reads the same as its one-line twin.

## Notes

- NIT: tests/test_land.py:3319: every item in the stop test starts at column 0, so no `- UNDONE:` case covers an indented item followed by a line at its own indent; passing 0 instead of the item's indent to `item_lines()` would pass the new tests {tests S low}

**Requirement coverage**

| Outcome | Test | Fails without the change? |
|---|---|---|
| A wrapped seed, dropped or bug item reads as its one-line twin, including split item text, collapsed whitespace and a blank line between continuation lines | `test_a_wrapped_undone_item_reads_as_its_one_line_twin` | Yes |
| A continuation stops at the next `- UNDONE:` or `- RECOVER:` line and at a line at the item's indent; `- RECOVER:` stops at a wrapped `- UNDONE:` line | `test_a_wrapped_undone_item_stops_at_the_next_item` | Yes |
| The landing shows the approver's disposition, not the seed fallback | `test_land_check_shows_a_wrapped_undone_items_disposition` | Yes |
| A one-line item reads as before | the existing undone, bug and proposal tests in `tests/test_land.py` | Guards against a regression |
| The approver's doc says an item may wrap | the `checks.md` section below | Yes |

**`checks.md`:** "The approver's doc says an undone item may wrap" is sound. I didn't run it. It squeezes whitespace before grepping, so a rewrap won't break it. I expect it to fail without the new sentence, pass with it and leave the tree unchanged.

**Runs**
- **Gate:** `build/round-1.gate.md` records PASS with `./round-check.sh` (scope: round, exit 0, tree unchanged). Its last 80 lines show only plugin validation, so I have no test count from it.
- **My run:** `uv run --group dev pytest -q -n 1 tests/test_land.py -k "wrapped_undone or one_line_twin"` gave `5 passed in 20.88s`.
