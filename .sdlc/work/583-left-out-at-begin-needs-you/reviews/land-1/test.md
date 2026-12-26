VERDICT: PASS

Every point of the intent's Outcome and Approach has a test that fails without it. The rebase conflicts in `train.py` and the factory README were resolved cleanly. I checked this from the diff and the gate records and ran no tests.

- **Begin records a stop for each change it leaves out.** `test_a_change_left_out_at_begin_records_its_stop` in `tests/test_land.py` seeds an earlier `recheck` step. It asserts the stop reads `after == "begin"`, that the problem holds the reason and the way on, and that one `ejections.jsonl` row exists with cause `refusal`. It also asserts a begin that refuses outright records nothing. Reverting `_record_left_out` fails it.
- **The need's wording.** `test_a_stop_at_begin_names_its_way_on` in `tests/test_sdlc.py` covers it at `test` and `shipped`, with the loop idle and not idle. It checks that commas become `;`, that empty problems fall back to `landing stopped at begin`, and that other stops keep their words.
- **Under Needs you on `status` and the board.** `test_a_change_left_out_at_begin_needs_you` in `tests/test_board.py` holds the run lock so the loop counts as running. It checks the column, the `status` placement and the `needs you:` line, then that a later recorded step clears the need.
- **Merge with 580.** `_record_left_out` reads only `left`. The kept-to-resolve changes (`kept`) record no stop, which matches the README text after the merge. The landing's own evidence ran the begin tests, and 580's tests (`kept_to_resolve`, `far_behind`) were in that selection.
- **The gate.** `build/land-1.gate.md` shows `GATE: PASS` for `./check.sh --remote`, exit 0, tree unchanged. I read the gate's last 80 lines, which are plugin validation output, so I saw no test count. `checks.md` does not exist, so there are no acceptance checks to judge.

## Notes
- NIT: tests/test_land.py:5452: no test runs begin twice to show the second stop replaces the first {tests S low}
- NIT: tests/test_board.py:3651: no test asserts the Landing pointer drops `rebase and ship again` for a begin stop {tests S low}

I ran no test command.
