I made the one kept ux change. Under **Not taken**, when every open seed is held by a change or a draft, the drawer now says "nothing free to start: All shows what holds each open seed". An empty register still says "no open seeds".

**What changed** (`scripts/board.html`, `seedsView()`): when no row matches the filter, the drawer checks whether any group still has rows or waiting seeds. It shows the new line only when the filter is Not taken and the register still has open seeds; otherwise it keeps "no open seeds". Waiting seeds count as open, because Not taken never shows them. I named the flag `anyOpen` so it doesn't shadow the page's drawer-state `open`. The **Ready to build** and **Needs a decision** filters still say "no open seeds" when they're empty, as before; the review only asked about Not taken. `docs/REFERENCE.md` now describes the new line in its passage on the drawer.

**Test added**: `tests/test_board.py::test_not_taken_says_nothing_is_free_when_every_seed_is_held`. It renders a register whose only row is held, and an empty one, and checks each one's empty-state text.

**Broken run**: I changed the new condition to `seedFilter === "free" && false`. The test failed on its assertion, getting "no open seeds" for both registers. I put it back and it passed.

I didn't run the full suite this round; the gate runs it on this rework. My first attempt at the broken run waited for a machine slot for 300s and ran nothing, so I reran it.

- BUILT: D1: Not taken is the default when the page loads, and the filter the person picks holds across polls and reopens until the page reloads. This round left that code alone.

## Evidence

- `uv run --group dev pytest -q tests/test_board.py::test_not_taken_says_nothing_is_free_when_every_seed_is_held`: it failed first (`[['no open seeds'], ['no open seeds']]`), then passed. With the condition broken it failed the same way, and it passed again once restored.
- `uv run --group dev pytest -q tests/test_board.py -k "seeds_view or seed_row or copy_button or theme_heading or not_taken or nothing_has_taken or filter_picked" tests/test_board_browser.py::test_the_register_count_opens_the_seeds_view`: 10 passed.
- `uv run --group dev ruff check scripts tests`: all checks passed. `uv run --group dev ruff format --check scripts tests`: 234 files already formatted.
- `git grep -n "no open seeds" -- docs README.md`: no matches, so no doc quoted the old text.
