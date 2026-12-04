VERDICT: PASS

The tests cover R1–R12, and the gate was green. I did not run the whole suite, as instructed.

## Notes
- **Coverage by requirement:**
  - R1–R5 are covered in `tests/test_factory_loop.py`. The R5 test, `test_an_untestable_line_still_stops_beside_a_person_step`, asserts `exhausted` is true and `untestable` is filled, so it fails if a report with both lines reworks.
  - R6 is covered by the golden case `approve-person`, which `test_every_prompt_matches_its_recorded_copy` checks against `tests/prompts/approve-person.txt`. The recorded copy shows the part worded as proposed. The existing `approve-*` goldens without `person` still pass, which shows the part is sent only when `person` is non-empty.
  - R7–R10 are covered in `tests/test_land.py`.
  - R8 is covered in `test_every_signal_has_a_kind`, which now reaches `person`.
  - R11 is covered by `test_autopilot_holds_a_change_with_a_person_step`. It asserts the stepped change is held with the quoted reason, is not passed to `train --begin`, and that the plain change lands.
  - R12 is covered by `test_the_person_line_is_documented`.
- **The tests can fail.** `test_a_person_step_keeps_the_batch_from_clearing` goes through the real `land-check` and `land --by auto`. The R10 test pins the `RUN_STEPS` set.
- **Gate.** `build/round-1.gate.md` reads `GATE: PASS` and `Exit: 0`, and the `claude plugin validate` output in it shows `Validation passed`. I did not find a test count in the part of the record I read.
- **Tests I ran.** I ran the `person` tests in `tests/test_factory_loop.py`, `test_the_landing_question_names_person_steps` and `test_autopilot_holds_a_change_with_a_person_step`, in the foreground. The result was `16 passed, 105 deselected`.
- **Checks.** There is no `checks.md` in the change folder, so there are no acceptance checks to judge.
- NIT: tests/test_factory_loop.py: `test_person_steps_read_the_run_s_builder_reports` covers the restart cutoff but not the upgrade round (`read_upgrade()`), which R2 also names. Add a case with `round-N.upgraded.md` {tests S med}
- NIT: tests/test_prompts.py: no case shows that a person's step alone never adds the `untestable` or `next-step` part, which R6 states. The `approve-person` golden implies it, but a direct assertion would say it plainly {tests S low}
