VERDICT: PASS

## Notes
- Check "A record's renames go through close's one helper": I expect it to pass. `land_record.py` has 0 `re.escape`, 0 `def renumber` and 2 `sdlc.closing._ids_renamed(` calls. I ran the three greps' counts directly, which doesn't run the check itself.
- I found no CHANGE and no PREEXISTING failure. I ran only the named tests, never the suite. The gate record `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, Scope: round).

## Evidence
- **Cost rows.** `factory.cost_rows()` is now a read of the file's bytes that returns `run_records.parse_costs(...)["rows"]`, or `[]` with no file. The new test `test_the_factorys_cost_rows_are_the_one_parsers` passes. It uses a costs file with one good row, one row with no `session`, and one line with an undecodable byte. The result is only the good row, and it equals `parse_costs`'s rows. So the bad line is skipped and no longer raises, and a row with no `session` is left out.
- **`built_after_raise`.** The factory copy now compares `d["text"]` with the raised line's text as it is. I didn't open the `run_records` copy; I read only its diff stat (3 lines changed). The shared fixture gains D7, a blocking line carrying `(supersedes D1)` whose `BUILT` line is in the same round. The factory test file's built-after-raise tests pass with it, and so does the pinned comparison in `tests/test_modules.py`. I didn't run the new test against the old code. So I haven't shown it fails there.
- **Rename helper.** I ran `tests/test_register_lands.py` with the new `test_ids_are_renamed_in_one_pass_by_one_function`. 23 tests passed in all across the targeted runs. `closing.py` and `land_record.py` now share the one helper.
