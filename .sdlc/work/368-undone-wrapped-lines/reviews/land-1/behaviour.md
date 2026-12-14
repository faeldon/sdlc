Running the targeted landing tests passed (16 of 16); now writing up the review.

VERDICT: PASS

A wrapped `- UNDONE:` item now reads as its one-line twin, which is what the intent's Outcome asks for. `test_land_check_shows_a_wrapped_undone_items_disposition` covers the end-to-end path: `land-check` shows the approver's `dropped` disposition, not the default seed. It passed on the rebased build with the other targeted tests (16 passed).

I found nothing to change. The rebase had no conflict, and the diff's code changes are confined to `approver.md`, `landing.py` and `tests/test_land.py`.

## Notes

- **Intent's path:** the intent names no command to run, so I used the change's own `land-check` test as the closest end-to-end path.
- **Matching a note:** `land_parts()` looks up the note's whole text, joined with single spaces (`note_items()`), then its first line. A wrapped item is joined the same way, so the two match.
- **Other readers:** my search of `plugins` and `scripts` for `UNDONE` and the two readers' names (Markdown matches excluded) showed only `read_proposals()` and `read_recover()` using these lines, plus the `UNDONE_RE` definition.
- **`checks.md`, "The approver's doc says an undone item may wrap":** I expect it to pass; I didn't run it. `plugins/factory/agents/approver.md` has the sentence "A long line may wrap onto lines indented under it" split across two lines, and the check squeezes whitespace before matching. It only reads the file, so it leaves the tree unchanged.
- **Suite:** I didn't rerun it. `.sdlc/work/368-undone-wrapped-lines/build/land-1.gate.md` records a PASS of `./check.sh` for this landing round.

## Evidence

$ uv run --group dev pytest -q tests/test_land.py -k "wrapped_undone or preexisting_item_as_a_bug or recover or files_each_approved_bug_once"
