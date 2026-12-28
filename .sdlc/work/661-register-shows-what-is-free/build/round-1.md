The Seeds drawer now opens on a new **Not taken** filter, which shows exactly the seeds the Seeds button counts. The full gate passed: `factory.py check 661` ran to its last step, `claude plugin validate`, which passed. A second `check` call afterwards only confirms that result; it didn't get a machine slot within 300s and ran nothing, and the gate record should still come from the first run.

## Slices built

1. **Each row says what holds it** (`scripts/sdlc.py`). In `next_up()`, the old `taken_ids` set is now built from a map, `holds`, from each taken id to what holds it:
   - for a nit, the change that takes it in, by its `Nits taken in:` / `Retire` line or by an open change's `idea:` / `fixes:` line;
   - otherwise `seed <lead>'s draft`, for a seed a draft holds.

   `taken_ids = set(holds)`, so `startable` is counted exactly as before. `_next_themes()` gives each row of `all` a `taken_by` (None when free). These rows are now copies, so `items` and `status`'s printed text are unchanged.
2. **The drawer** (`scripts/board.html`).
   - `["free", "Not taken"]` is first in `SEED_FILTERS` and is the default.
   - The Not taken filter shows only rows with no `taken_by`.
   - Under the other filters, a taken row shows `held by <taken_by>` and has no copy button.
   - The filter is still only ever set by clicking a pill, so it holds across polls and when the drawer is closed and reopened.
3. **Docs**: `docs/REFERENCE.md` (the drawer's filters, the `held by` line, the filter holding until the page reloads) and the `register()` docstring in `scripts/board.py`.

## Tests added, and each one broken to prove it can fail

- `tests/test_next_up.py::test_a_taken_row_says_what_holds_it` checks `taken_by` on a nit taken in by `Nits taken in:`, on a nit taken by a change's `fixes:` line, on a draft's lead and on its other seed, and None on the free rows. It also checks that the number of free rows equals `startable`.
  - **Broken run:** I set `r["taken_by"] = None` in `_next_themes()`. The test failed on its assertion (`{'2026-10-07-1': None} != {'2026-10-07-1': '009-tidy'}`, …). Restored, green.
- `tests/test_board.py::test_the_drawer_opens_on_what_nothing_has_taken` uses a real repo with an open change taking in a nit and a seed draft. It checks that `register()`'s count is 2 and the first pill, pressed, reads `Not taken 2`. Neither taken row shows under it. Under All each taken row says `held by …` with no button, while a free row keeps its button.
  - **Broken run 1:** I made the Not taken filter show every row. The test failed with `'Not taken 4' == 'Not taken 2'`.
  - **Broken run 2:** I stopped taken rows from showing `held by`. The test failed because the `held by seed 2026-11-01-1's draft` text was missing.
  - Both restored, green.
- `tests/test_board.py::test_the_filter_picked_holds_across_polls_and_reopens` drives the page's own render and clicks: it opens on `free`, keeps `ready` after a poll repaints, and keeps it after a close and reopen.
  - **Broken run:** `paintSeeds()` reset the filter to `free`. The test failed with `['free','free','free'] == ['free','ready','ready']`. Restored, green.
- **Existing tests updated** because the default filter and the row shape changed:
  - `test_the_seeds_view_and_a_seed_card_are_built_from_their_fields` and `test_every_ready_row_has_one_copy_button` (`tests/test_board.py`) now set `seedFilter = 'all'`, since waiting rows only show under All.
  - `test_next_up_rows_carry_their_entry_lines` (`tests/test_sdlc.py`) now expects `taken_by: None` on the row.
  - The browser test `test_the_register_count_opens_the_seeds_view` (`tests/test_board_browser.py`) now checks the drawer opens on `Not taken 3`, then clicks All before reading the waiting seed's `After:` line.

No `plan.md` and no `checks.md`. `notes.md` has two unticked items, both left out of scope:
- The Next up box can still name a ready idea that a seed draft holds.
- An entry with no id is counted by `startable` but has no row in the drawer (legacy registers only).

- DECISION: [default: spec] Open on Not taken when the page loads, and keep the filter the person picks, across polls and reopens, until the page reloads? Going ahead with this unless told otherwise.
  - OPTION: default on load, held after a pick — same as how the filter behaves today; a person who picked All keeps seeing All
  - OPTION: Not taken on every open — the drawer always starts at what's free; a picked filter is lost when the drawer closes
  - WHY: the intent asks that the picked filter is still held as today, and today nothing resets it

- UNTESTABLE: none

- SKIP REVIEW: behaviour: none

## Evidence

- `uv run --group dev pytest -q tests/test_next_up.py::test_a_taken_row_says_what_holds_it` failed first with `KeyError: 'taken_by'`, then passed.
- `uv run --group dev pytest -q tests/test_board.py::test_the_drawer_opens_on_what_nothing_has_taken` failed first with `'all' == 'free'`, then passed.
- The broken runs above each failed on their assertion, and passed again once restored (`3 passed`).
- `uv run --group dev pytest -q -n 1 tests/test_board.py tests/test_next_up.py`: 2 failed (the two old-default tests, since updated), 717 passed, 87 skipped. After updating, those two plus the heading test: `3 passed`.
- The first `factory.py check 661` (remote gate) was red on `test_next_up_rows_carry_their_entry_lines` and `test_the_register_count_opens_the_seeds_view`. After updating them: `2 passed`, the browser test run locally.
- The second `factory.py check 661` ran to `✔ Validation passed`, the gate's last step. A third call didn't get a machine slot within 300s (exit 75) and ran nothing.
- `uv run --group dev ruff check scripts tests`: clean. `ruff format --check`: 234 files already formatted.
- Docs search: `git grep -n "Ready to build\|Needs a decision"` and `git grep -n "All, Ready\|three filters\|SEED_FILTERS"` over `README.md`, `docs/`, `plugins/factory/README.md` and `scripts/board.py`. Only REFERENCE.md lines 1282 and 1566 (the `status` groups, not the drawer, so left as they are) and line 1909 (the drawer, rewritten) matched.

The check reported that the gate mirror's Actions budget runs out around 2026-12-29, before the month resets on 2027-01-01.
