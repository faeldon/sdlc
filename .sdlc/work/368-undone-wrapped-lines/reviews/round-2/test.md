VERDICT: PASS

The kept change was made. `test_a_wrapped_undone_item_reads_as_its_one_line_twin[backticked]` writes the item in one pair of backticks and compares it with the bare line. Without `factory.unwrapped()` in `read_proposals()`, the backticked line would not match `UNDONE_START`, so nothing would be read and the assertion would fail.

## Notes

- NIT: tests/test_land.py:3319: every item in the stop test starts at column 0, so no `- UNDONE:` case covers an indented item followed by a line at its own indent; passing 0 instead of the item's indent to `item_lines()` would pass the new tests {tests S low}

**On that nit:** the gap is still there, but its first clause is inaccurate. The stop test does have items indented by two spaces. None of its indented `- UNDONE:` items is followed by a plain line at that same indent. The fix is one such line in `test_a_wrapped_undone_item_stops_at_the_next_item`, asserting that the line isn't joined to the item.

**Coverage**
- **Wrapped items:** the seed, dropped and bug cases each read as their one-line twin. This includes item text split across lines, collapsed whitespace and a skipped blank line.
- **Backticks:** now covered by the new `backticked` case.
- **Stopping at the next item:** covered by `test_a_wrapped_undone_item_stops_at_the_next_item`.
- **The landing's question:** `test_land_check_shows_a_wrapped_undone_items_disposition` checks that the drop is shown instead of the seed fallback.

**`checks.md`:** "The approver's doc says an undone item may wrap" is sound, and I did not run it. It squeezes whitespace before the grep, so a rewrap won't break it. I expect it to fail without the new sentence, pass with it and leave the tree unchanged.

**Runs**
- **Gate:** `build/round-2.gate.md` records PASS (`./round-check.sh`, scope: round, exit 0, tree unchanged). The output it keeps is only plugin validation, so it gives no test count.
- **My run:** `uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py -k "wrapped_undone or recover"` gave `14 passed, 229 deselected in 8.46s`.
