VERDICT: PASS

## Notes

- **Gate:** `build/round-1.gate.md` is green (`./check.sh --round --remote`, Scope: round, exit 0). I ran no tests myself and relied on that record and the builder's report.
- **Requirement coverage:**
  - **Cost rows (read once, undecodable byte skipped, row with no `session` left out):** `tests/test_board.py::test_the_factorys_cost_rows_are_the_one_parsers` covers all three. It puts a `\xff` line and a session-less row in the file, and old `cost_rows()` would have raised on the first.
  - **`built_after_raise` copies:** D7 is a blocking line carrying `(supersedes D1)`, built in its own round. `test_a_built_line_after_the_raise_in_its_own_round_counts` expects it built, and it read as `changed` on the old code. `test_modules.py::test_core_reads_unbuilt_answers_as_the_factory_does` runs the same fixture against core's copy, so both copies are pinned.
  - **One-pass rename:** `test_ids_are_renamed_in_one_pass_by_one_function` covers the chain `-1→-2`, `-2→-3`, a longer id left alone, an empty map, and that `_renamed()` goes through the helper. The record's path is unchanged and still covered by the existing rename tests in `test_record_pull_request.py`, `test_register_lands.py` and `test_register_github.py`.
  - **Unchanged behaviour and the `./check.sh` outcome:** the green gate covers both.
- **`checks.md`, "A record's renames go through close's one helper":** I did not run it. Three plain greps on `land_record.py`: no `re.escape`, no `def renumber`, and exactly two `sdlc.closing._ids_renamed(` calls. It fails if the second copy of the rename returns. It leaves the tree unchanged, and it avoids the multi-word-phrase trap.
- **Reader of an agent's reply:** `built_after_raise` is the only change that reads free-form builder output. The blocking line carrying the words is the one shape the new test covers, and I found no real history shape it misses.
- **Test command:** no test run by me. The gate's record is the suite result.
