VERDICT: PASS

I found no requirement without a test that would fail if the code were missing. Each test I judged can fail.

## Notes

**Requirement map** (all in `tests/test_machine.py` unless named):
- **R1:** `test_a_slot_free_read_never_enters_the_pool` makes `machine_slots` raise if entered. `test_a_slot_free_read_runs_with_the_agents_room_full` holds the slots for real, forces memory pressure, and compares the pool files before and after. The same test also shows a call off the list still exits 75.
- **R2:** `test_a_listed_read_is_slot_free` and `test_a_call_off_the_list_holds_its_slot` cover every pass and refusal the spec lists, plus a few extra shapes.
- **R3:** `test_sed_by_line_number_and_ls_are_slot_free` and `test_any_other_sed_or_ls_holds_its_slot` cover each pass and refusal, including options after the script, `w`, `e`, `s///p`, `/x/p` and paths outside the checkout.
- **R4:** `test_paths_are_judged_from_where_the_command_runs` runs a matrix over four programs: absolute inside, `..`, a link out, a link in, and running from a subdirectory. `test_a_read_from_outside_the_checkout_holds_its_slot` covers a working directory outside the checkout.
- **R5:** `test_a_script_that_cant_be_read_for_certain_holds_its_slot` covers a malformed `eval` ending. `test_a_comment_holds_its_slot` covers the apostrophe case. `test_an_error_while_judging_holds_the_slot` covers `OSError`, `ValueError` and `RuntimeError`.
- **R6:** `test_a_slot_free_read_comes_through_as_the_bare_command` compares the bare run with the wrapped one on stdout, stderr, exit and the written pwd file. That includes `grep -q` finding nothing (exit 1). `test_a_slot_free_reads_environment` compares the session marker and `SDLC_CPUS`, and checks that `SDLC_MACHINE_HELD` is absent.
- **R7:** `test_the_audit_counts_a_slot_free_read` runs three calls and checks that one use row exists and that `COMMAND_SLOTS_OFF` isn't written. The note's wording is asserted in `test_an_unheld_command_turns_command_slots_off`.
- **R8:** the existing hold, wait, share and use-row tests are kept. The only existing test the diff changes is `test_sessions_outside_a_change_report_the_audits_note`, where the note's wording is updated.
- **R9:** `tests/test_train.py` adds `ls src` to `READ_ONLY_REFUSALS` and keeps `sed -n 1p README.md` there. `landing.py` is not edited.
- **R10:** covered by the `checks.md` section.

**The run:**
- **Gate record:** `build/round-1.gate.md` has two attempts. Attempt 1 failed once, on `tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses` (1 failed, 8722 passed, 109 skipped). Attempt 2 passed (`./check.sh --round`, exit 0, plugin validation passed), and the record's top line is `GATE: PASS`.
- **My run:** I ran the slot-free, hold, path, comment, error, audit and unheld-command tests in `tests/test_machine.py` by keyword: `pytest -n 2 tests/test_machine.py -k "slot_free or slot-free or listed_read or off_the_list or sed_by_line or any_other_sed or judged_from or outside_the_checkout or cant_be_read or comment_holds or error_while or audit_counts or unheld_command"`. All 89 passed.

**`checks.md`:** there is one section, "The docs say what a slot-free read is". It chains `grep -q slot-free` over the four named pages. It would fail if any page were rewritten without the term, and it leaves the tree unchanged. I did not run it.
