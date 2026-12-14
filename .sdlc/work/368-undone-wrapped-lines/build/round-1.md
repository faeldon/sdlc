I fixed `read_proposals()` so a `- UNDONE:` line wrapped onto indented lines now reads the same as the item written on one line. Its text, its `→` disposition and a bug's severity, paths and title are all read correctly, so the landing shows and files what the approver proposed instead of falling back to a seed. I reran the cited command unpiped this time: ruff is clean and the five new tests pass. The work is uncommitted, and the gate's result goes in `build/round-1.gate.md`.

**What changed** (Tier 1, three files, so no `plan.md`):
- **`landing.py`:** a new shared helper, `item_lines()`, collects the indented lines under an item. It skips blank lines and stops at a line indented no deeper than the item's, or at any `- UNDONE:` or `- RECOVER:` line, including one in backticks.
- **`read_proposals()`:** it uses that helper. A wrapped item's lines are joined with single spaces, with extra whitespace collapsed, the same way `note_items()` joins a note. So the joined text matches the note exactly, as `land_parts()` requires. An item on one line is read exactly as before. `UNDONE_RE` is unchanged.
- **`read_recover()`:** it uses the same helper instead of its own copy. It now stops at any line starting `- UNDONE:`. Before, it stopped only at a complete one-line item, so it would have swallowed a wrapped one.
- **Other readers:** there are none to change. Nothing else in `plugins/factory/scripts` or `scripts` reads `- UNDONE:` lines: `factory_records.py` and `uncarried()` never mention them, and `UNDONE_RE` is used only in `read_proposals()`.
- **`approver.md`:** it now says an undone item may wrap onto indented lines, and how far a wrapped item is read.
- **`checks.md`:** one new acceptance check confirms that sentence is in `approver.md`. Since only an edit removing it could fail, it's a check rather than a suite test. It exits 0 now.

**Tests added** (`tests/test_land.py`):
- `test_a_wrapped_undone_item_reads_as_its_one_line_twin`, run for a seed, a dropped and a bug item. It covers the disposition on the next line, the item's own text split across lines, and a blank line inside a bug's paths. Each must read identically to its one-line version.
- `test_a_wrapped_undone_item_stops_at_the_next_item`: a wrapped item stops at the next `- UNDONE:` or `- RECOVER:` line, even a more deeply indented one, and at a line back at its own indent. A `- RECOVER:` item stops at a wrapped `- UNDONE:` line.
- `test_land_check_shows_a_wrapped_undone_items_disposition`: `land-check` shows the approver's `dropped` for a wrapped item, not the seed fallback.

**Results:**
- The five new test runs failed before the fix, showing the seed fallback or no proposal read, and pass after it.
- The 21 existing undone, recover, bug and seed tests in `tests/test_land.py` pass.
- I also ran all of `tests/test_land.py`, `tests/test_skills.py` and `tests/test_archive.py`: 953 passed. That run went past the 10-minute foreground limit and finished in the background, so its result isn't usable as evidence and I haven't cited it below.

**One extra behaviour:** an `- UNDONE:` line written inside a single pair of backticks now reads as the plain line, because it goes through `factory.unwrapped()` as `read_recover()` already did. Before, such a line didn't read at all. The intent's Approach asks for this.

Nothing was left in `notes.md`.

- UNTESTABLE: none

No decisions raised.

## Evidence

$ uv run --group dev ruff format plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev pytest -q tests/test_land.py -k "wrapped_undone or wrapped_undone_items_disposition"
$ tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'A long line may wrap onto lines indented under it'
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_land.py -k "undone or recover or proposal or approver or bug or seed"
