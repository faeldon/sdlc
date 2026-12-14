VERDICT: PASS

The rework only touched `tests/test_land.py`, and the kept change is made. `test_a_wrapped_undone_item_reads_as_its_one_line_twin` now has a `backticked` case that writes `` `- UNDONE: <note> → seed: Rename the flag` `` and asserts it reads the same as its one-line twin. By reading the code, I expect it to fail without `factory.unwrapped()`, because `UNDONE_START` doesn't match a line that begins with a backtick.

The end-to-end path is covered by `test_land_check_shows_a_wrapped_undone_items_disposition`: `land-check` shows the approver's `dropped` disposition, not the seed fallback. It passed with the other targeted tests (15 passed).

## Notes

- **`checks.md`, "The approver's doc says an undone item may wrap":** I expect it to pass; I didn't run it. `plugins/factory/agents/approver.md` has "A long line may wrap onto lines indented under it", split across two lines, and the check squeezes whitespace before matching. It only reads the file, so it leaves the tree unchanged.
- **Suite:** I didn't rerun it. `.sdlc/work/368-undone-wrapped-lines/build/round-2.gate.md` records a PASS for this round, with `Scope: round`.
- **Earlier scratch runs:** I didn't repeat round 1's end-to-end scripts, since the rework changed no production code.

## Evidence

$ uv run --group dev pytest -q tests/test_land.py -k "wrapped_undone or preexisting_item_as_a_bug or recover"
