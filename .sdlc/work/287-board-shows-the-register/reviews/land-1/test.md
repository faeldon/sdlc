VERDICT: PASS

Every requirement R1–R9 has a test that fails without it. The change's tests survived the rebase, and the conflict resolution in `tests/test_board.py` is clean. It has no conflict markers, and 265's `test_a_direct_step_sits_at_rework` and 287's register and seed block both stayed. The gate record `build/land-1.gate.md` (`./check.sh`, exit 0) is green. Its quoted tail holds only plugin-validation output, so I can't give a pytest count from it.

## Notes
- **R1, R3:** `test_the_register_is_status_s_ranking` compares the state's `count`, `groups` and `next` to a separate `next_up()` call. It also checks the waiting seed appears only under `waiting`, and that rows plus waiting seeds equal `count`.
- **R2:** `test_next_up_rows_carry_their_entry_lines` covers a bug's `Severity:`, `Priority:`, `Issue:` and `After:`, and a nit's `Cost:`.
- **R4–R6:** `test_a_seed_folder_shows_a_card_until_it_opens` and `test_a_seed_card_says_whether_its_spec_writer_runs_or_its_draft_waits` cover the four states, the timed-out session reading `undrafted`, the title fallback, and an unreadable `intent.md`.
- **R7:** the name checks are extended, and `test_the_seed_reader_is_a_pinned_copy` runs both implementations on the same sample folders.
- **R8:** the two existing write-nothing and `/file` tests now run with a register and seed folders in the repo.
- **R9:** the static page test and the Playwright case that clicks the count and finds the marked row.
- **`checks.md`:** none exists, and none is needed. Every requirement is covered by a test in the suite.
- **Command run:** `uv run --group dev pytest -q tests/test_board.py -k "direct_step or seed or register or render_key"` gave 7 passed.
- NIT: tests/test_board.py:1230: the loosened `render` key regex `st\.changes[^\]]*` would also accept other additions to the key. `test_the_render_key_holds_what_is_shown` pins the exact key, so the risk is covered. {tests S low}
