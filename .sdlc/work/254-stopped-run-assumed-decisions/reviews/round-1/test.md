VERDICT: PASS

Every requirement R1–R12 has a test that fails without it, and I found no test that can't fail.

## Notes

- **Requirement coverage.**
  - R1, R3: `test_preflight_reads_the_ledger_s_open_lines`, `test_preflight_s_decisions_part_is_empty_without_a_ledger` and `test_preflight_refuses_an_open_blocking_line`. The fixture holds a look line, superseded, settled, decided and autopilot-answered lines, and a default with no options. The garbled-box case is covered too.
  - R2: the three new rows in `test_ship_branches_condition`, and `test_preflight_names_assumed_md_for_a_stopped_run`, which checks the order with and without `decision.md`.
  - R4–R6: the question's clause is tested for one, several and none open, and for `--changed` as a single id, several and a repeated id. R5's refusal is parametrized over a look, a ticked default, a blocking line, an unknown id and a word. The preview block's position and both line forms are checked. `--changed` is accepted with `--preview` and `--nits` is refused, in `test_preview_refuses_question_only_flags_but_changed`.
  - R7–R8, in `tests/test_ship_ledger.py`: the refusal names each line's id and its line number and writes nothing. The tick test compares byte for byte against `landing.py`'s own tick expression, which it reads from the landing's source, so a drift in either fails. It also asserts that `autonomy_counts()` reads the ticked line as `confirmed`. The unknown, blocking, look and superseded ids are each refused with the file unchanged. A rerun is harmless, and a default the landing already confirmed may be named again.
  - R9: `RECORD_NAMES` gains the new names, and `test_sub_lines_is_the_factorys` pins `sub_lines` to the factory's on five inputs.
  - R10: `test_a_change_without_a_ledger_ships_as_before` asserts the question and preview text.
  - R11: no diff under `plugins/factory/`, and the gate is green.
  - R12: `test_ship_s_assumed_branch_confirms_and_changes_by_the_script`, plus the two rewritten factory.md tests that now read `assumed.md`.
- **Gate.** `build/round-1.gate.md` records `GATE: PASS` on attempt 2. Attempt 1 failed with "11 failed, 4430 passed, 30 skipped". Its visible failure was the `test_archive.py` `_ship_all` helper, which `cmd_ship` now refuses over open defaults. The rework fixed it by passing `--confirmed` in the helper. I also ran `tests/test_ship_ledger.py` and `tests/test_modules.py` on their own: 73 passed.
- **Edited existing tests.** `tests/test_archive.py` changes one expectation, `defaults_open` from 1 to 0. That is the intended effect, since ship now ticks the default. The spec's "pass unchanged" list names `test_preflight`, `test_findings` and `test_sdlc`, not `test_archive`, so this is within scope.
- **Checks.** There is no `checks.md`, and none is needed. Nothing here is an acceptance check that only a revert could fail.
- **NIT: tests/test_preflight.py: no test pushes the preview past 40 lines with a long `Assumed decisions:` block.** R6 says the cut applies to the preview as a whole, and it relies on existing behaviour. {tests S low}
