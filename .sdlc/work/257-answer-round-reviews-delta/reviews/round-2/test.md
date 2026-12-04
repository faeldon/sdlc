VERDICT: PASS

Both changes kept last round were made, and the gate record shows a green run.

## Notes
- **R3 (`ui`/`ux`):** `test_the_ui_reviewers_join_an_answer_round_by_its_delta` is parametrized. With the delta on a `[ui] paths` file, `missing` holds `ui` and `ux`. With the delta off it, neither is in `missing`. It would fail if `answer_round()` dropped that branch.
- **R4 (round N-1 before `first`):** `test_an_answer_round_starting_a_restart_reviews_in_full` builds a restart round, and its answer is a real record. It asserts a full list and `why == "round 3 isn't a settled round of this run"`.
- **Last round's nit (unvouched append, `tests/test_factory_agent.py:1228`):** `test_an_answer_added_to_an_unvouched_record_records_nothing` at line 1278 now covers it.
- **Gate record:** `build/round-2.gate.md` reads `GATE: PASS`, from `./check.sh`. I did not run the suite.
- **Named tests I ran:** `uv run --group dev pytest -q tests/test_factory_loop.py -k "ui_reviewers or starting_a_restart or restart_round"` gave 4 passed.
- **No `checks.md` sections** were in play.
- NIT: tests/test_factory_loop.py:1924: `test_a_restart_round_reviews_in_full` still passes only because the restart round never gets a record. It doesn't show a restart round with a forged or stale record staying full. The new R4 test now covers a restart round with a real record. {tests S low}
