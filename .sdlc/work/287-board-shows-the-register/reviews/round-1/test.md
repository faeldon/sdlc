VERDICT: PASS

Every requirement R1–R9 has a test that fails without it. The gate record (`build/round-1.gate.md`, `./check.sh`, exit 0, 315s) is green, and I ran no tests myself. The gate's quoted tail holds plugin validation output but no pytest count, so I can't report one.

## Notes
- **R1, R3** (`test_the_register_is_status_s_ranking`): compares the state's `count`, `groups` and `next` to a separate `next_up()` call on the same repo. It checks the waiting idea appears only under its theme's `waiting` with its `After:` title and has no `command`. It also checks that rows plus waiting seeds equal `count`.
- **R2** (`test_next_up_rows_carry_their_entry_lines`): covers a bug with `Severity:`, `Priority: high`, `Issue: #12` and `After:`, and a nit with `Cost: S`.
- **R4–R6** (`test_a_seed_folder_shows_a_card_until_it_opens`, `test_a_seed_card_says_whether_its_spec_writer_runs_or_its_draft_waits`): the first checks the card's exact shape, and that a folder with `opened`, one without `entry.md`, and a removed folder each show nothing. The second covers all four states, including a session past `AGENT_TIMEOUT` with no row (reads `undrafted`). It also covers a heading fallback and an unreadable `intent.md` becoming a `problems` line.
- **R7:** `test_no_seed_folder_is_named_outside_its_reader` shows its checker catching each case first. `test_the_seed_reader_is_a_pinned_copy` runs both implementations on four sample folders.
- **R8:** both existing tests are extended with a register and seed folders. They check byte and mtime equality of the reports folder, a 404 for seed paths, and no new files in the git common dir.
- **R9:** the static test checks the header button, the view and row builders, the card builder, and `aria-current`. The browser test (`test_the_register_count_opens_the_seeds_view`) clicks the count and finds the one marked row. It also checks focus trapping, Escape, and the seed card.
- `test_a_register_that_wont_read_is_a_problem_not_a_failure` covers a failure path the spec doesn't name.
- `checks.md`: none exists, and none is needed.
- NIT: tests/test_board.py:1230: the loosened `render` key regex `st\.changes[^\]]*` would also accept other additions to the key. `test_the_render_key_holds_what_is_shown` pins the exact key, so this is covered. {tests S low}
