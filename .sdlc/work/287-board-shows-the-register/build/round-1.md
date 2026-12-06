The board now shows the register's open seeds and any seed group the factory is drafting, with a test for every requirement R1–R9. I ran all the cited commands again just now, unpiped, and each passed. The run of the feature-map command the script rejected had failed on two AGENTS.md lines I had pushed past 100 columns. I reflowed them and that test now passes.

My one full gate run, before that reflow, failed only on that AGENTS.md test (1 failed, 4701 passed). I haven't run the whole gate since; the script's gate will. Everything is uncommitted.

## Slices built

1. **Register rows (R2, R3).** `next_up()`'s rows now carry `severity`, `priority` and `after`. Nit rows in `all` carry `cost`, `issues: []` and `after: []`. Each theme group in `all` gains `waiting`: its waiting seeds in register order, with no command. `status` prints none of this, and the existing status and next_up tests pass unedited.
2. **Register on the board (R1).** `board.register()` makes one `sdlc.next_up()` call on `analyze(root)["open"]` and returns `{count, groups, next}`. It never re-ranks. If the register won't read, the state carries a `problem` instead of failing.
3. **Seed cards (R4–R6).** A new section in `factory_records.py` reads the seed folders under the factory's own names. Each card has a `state`:
   - `intent`: no draft intent yet.
   - `specifying`: the spec-writer is running, for up to `AGENT_TIMEOUT`.
   - `waits`: the draft waits for the person's yes.
   - `undrafted`: a Tier 2 with no spec draft.

   A folder with no `entry.md`, or one already opened, shows nothing. A file that won't read becomes a line in the card's problems.
4. **Pin (R7).** The new names are in `RECORD_NAMES`, so the existing shared-names test pins their values. `ENTRY_RE` is listed as unrelated for `sdlc.py`, which has its own. I wrote the reader-vs-`factory.py` test after its code, so I broke the copy's tier reading on purpose, saw the test fail, and restored it.
5. **Read-only (R8).** The "writes nothing" and `/file` tests now run with a register and seed folders present. `/file` returns 404 for any path into a seed folder or the register, and the seed folders' bytes and modification times are unchanged after `/state.json` is read.
6. **The page (R9).** The header has a count button that opens the register in the existing drawer, with the file list and Raw button hidden. The next seed is marked and named at the top, and focus returns to the button on close. Seed cards sit in Designing and show how long the spec-writer has been running.
7. **Docs.** README, `docs/REFERENCE.md` (*The board*), AGENTS.md (the board's and the factory's paragraphs) and both module docstrings.

## Tests added
- `test_sdlc.py::test_next_up_rows_carry_their_entry_lines` (R2): red on the missing `severity` key, then green.
- `test_board.py`:
  - `test_the_register_is_status_s_ranking` (R1, R3) and `test_a_register_that_wont_read_is_a_problem_not_a_failure`: both red before the code.
  - `test_a_seed_folder_shows_a_card_until_it_opens` (R4, R6) and `test_a_seed_card_says_whether_its_spec_writer_runs_or_its_draft_waits` (R5, R6).
  - `test_the_seeds_view_and_seed_cards_are_built_from_the_state` (R9): red before the page change.
  - The R8 extensions, and a register-and-seed-card check in `test_the_board_fixture_shows_every_card_state`.
- `test_modules.py`: `test_the_seed_reader_is_a_pinned_copy` and `test_no_seed_folder_is_named_outside_its_reader` (R7).
- `test_board_browser.py::test_the_register_count_opens_the_seeds_view` (R9). The board fixture gains a register and a running seed draft as flat files in `changes/`, so the UI review's screenshots show them too.

## Named runs
- **Slices' tests:** 571 passed, 29 skipped. The skips are the ones `test_board.py` already had.
- **Browser tests:** 7 passed, none skipped.
- **Feature map and the AGENTS.md test:** 11 passed.
- **Lint and format:** ruff check and the format check are clean.

## What changed in `plan.md`
- I wrote the plan, then added a "Departures while building" section:
  - **Name check.** The check for seed-folder names flags a path joined with `"seeds"`, `"entry.md"` or `"opened"`, not the bare word. Core already uses `"seeds"` and `"opened"` as plain dict keys.
  - **Title fallback.** Without a `# NNN — ` heading, a card's title is the lead entry's heading (R6). `factory.py` falls back to the slug instead, so the pin compares titles only where the heading exists.
  - **Unreadable intent.** A draft whose `intent.md` won't read follows the Tier 2 rule.
- I edited two existing tests in `test_board.py`, because they pinned the page's one render key: `test_the_render_key_holds_what_is_shown` and `test_needs_you_comes_first_at_phone_width_and_nowhere_else`. That key now also holds the seed cards and the register, and still holds seconds as the page shows them.

Nothing was left in `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py::test_agents_md_names_every_state_write_and_factory_read
$ uv run --group dev pytest -q -n auto tests/test_board.py tests/test_board_browser.py tests/test_modules.py tests/test_feature_map.py tests/test_next_up.py tests/test_inbox.py tests/test_bugs.py tests/test_sdlc.py::test_next_up_rows_carry_their_entry_lines
$ uv run --group dev pytest -q -rs tests/test_board_browser.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
