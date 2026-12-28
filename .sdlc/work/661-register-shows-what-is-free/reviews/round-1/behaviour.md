VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- Everything I needed ran. I didn't run the full suite. The gate record `build/round-1.gate.md` shows PASS for `./check.sh --round --remote`.
- The browser test change (`tests/test_board_browser.py`) is a 3-line edit, and I didn't run it. The gate covers it.
- The Open question, whether Not taken is the default on every open or only until the person picks another, has an answer in the build: `seedFilter` starts at `"free"` and keeps the person's pick across polls, as it did before. The intent's Outcome asks for exactly this.

## Evidence
I read the working-tree diff against the intent's Approach and Outcome.

- **`scripts/sdlc.py`:** `next_up()` now builds a `holds` map from each taken id to what holds it. A draft gives `seed <lead>'s draft`. An open change that takes in a nit gives the change itself. `taken_ids` is `set(holds)`, so the Seeds button's `startable` count and the new field read the same set. `_next_themes` copies each row and sets `taken_by` to the holder, or None for a free or waiting row.
- **`scripts/board.html`:** `["free","Not taken"]` is first in `SEED_FILTERS` and is the default. Its predicate is `!r.taken_by`. A taken row shows `held by …` in place of the copy button, under All and the other filters.
- **`scripts/board.py` and `docs/REFERENCE.md`:** the `register()` docstring and the reference doc are updated. `register()` still reshapes `next_up()` and never re-ranks it.
- **Tests:** I ran the named tests in `tests/test_next_up.py` and `tests/test_board.py` that cover taken, free, held, register and seeds. All 48 passed. They pin the three behaviours the Outcome names. The button and the Not taken pill agree. A taken nit and a draft-held seed are left out of Not taken. Under All, a taken row shows what holds it and offers no command.
