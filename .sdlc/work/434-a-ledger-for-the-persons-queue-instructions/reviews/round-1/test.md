VERDICT: PASS

Every requirement R1–R18 maps to a test or a check that would fail without the change, and the gate was green. I read the spec, the plan, the test files, `checks.md` and the gate record. I ran no tests. The gate record is the suite's result, and I raised no finding that needed a named test run.

## Notes
- Gate record `build/round-1.gate.md`: "GATE: PASS", Attempt 1, `./check.sh`, Exit 0, 511.0 s, Tree unchanged. I didn't pull a test count from it.
- **R1, R2, R3:** `test_instruct_writes_a_line_from_the_words_file`, `test_no_flag_takes_the_persons_words`, `test_instruct_refuses_and_writes_nothing` and `test_instruct_refuses_through_an_agents_child_env`.
  - The refusal test is parametrised and compares the ledger bytes before and after, and checks the words file is left in place.
  - The `child_env()` test also asserts the marker is set.
- **R4:** `test_a_pointer_is_found_or_refused` runs one accepted and one refused pointer of each of the four kinds.
- **R5:** `test_close_appends_and_never_rewrites` asserts the earlier row is unchanged and refuses an unknown id, an already-closed id and an agent session.
- **R6, R7:** `test_a_line_closes_when_its_change_lands` makes a real `Close` commit and covers the stale (dropped) case. It asserts the ledger bytes are unchanged. `test_list_prints_open_lines_and_writes_nothing` and the missing-ledger test cover R7.
- **R8, R9:** `tests/test_status.py` covers the section and the JSON. `test_the_state_lists_the_persons_open_instructions` in `tests/test_board.py` covers `state()` and checks the band is built with `h()`, not `innerHTML`.
- **R10, R11, R12:** the start, seed-start and `released_by()` tests, plus `test_released_survives_a_missing_or_unreadable_ledger` and `test_land_close_reports_released_whatever_the_supervisor_ledger`.
  - `test_a_line_changes_nothing_start_decides` asserts `released` is equal with and without the line, and that the change folder and both HEADs are unchanged.
- **R13:** the pin test in `tests/test_modules.py` runs three ledger texts through both copies, with and without the open names.
- **R14:** the existing skill rules tests, with `instruct` added to the land skill's rule list.
- **R18:** `test_two_writers_never_share_an_id` is marked `portable`. It writes 10 lines from two threads and asserts the ids are exactly S1–S10.
- **Checks in `checks.md`:**
  - *Supervisor ledger named in AGENTS.md* is two greps for specific tokens. I expect it to pass, since AGENTS.md now holds both.
  - *Train stop reads the landing commit alone* is a negated grep on `landing.py`. I expect it to pass, and it fails if the old expression is put back.
  - *Output checks pointer reworded* squeezes whitespace before grepping, so a rewrap can't break it. I expect it to pass.
  - None of them edits the tree.
- **Open defaults D1–D3:** the builder's choices are visible in `decisions.md`. They don't change a verdict.
- NIT: tests/test_supervisor.py:378: `test_two_writers_never_share_an_id` calls `append_instruction` directly. A concurrent `cmd_instruct` run would also cover the words-file removal under the lock. {tests M low}
