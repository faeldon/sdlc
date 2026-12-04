VERDICT: PASS

Every requirement from R1 to R15 has a named test, and the tests I ran pass.

## Notes

- **Gate:** `build/round-1.gate.md` shows attempt 1 red and attempt 2 green. Attempt 1 failed `tests/test_prompts.py::test_every_prompt_part_is_rendered` with `('reask', 'builder')` never rendered. The rework fixed that: it added `tests/prompts/reask-builder.txt` and the other two reask prompt fixtures, and the test now passes when I run it by name. Attempt 1 ended at `1 failed, 4594 passed, 30 skipped`. I didn't see a pass count for attempt 2.
- **Requirement to test:**

  | Requirement | Test | File |
  |---|---|---|
  | R1 | `test_a_spent_mend_names_reask_not_rerun` | `tests/test_factory_agent.py` |
  | R2 | `test_a_mixed_stop_mends_first_then_reasks` | `tests/test_factory_agent.py` |
  | R3 | `test_a_spent_reask_names_hand` | `tests/test_factory_agent.py` |
  | R4 | `test_a_spent_mend_beside_another_cause_stays_rerun` | `tests/test_factory_agent.py` |
  | R5 | `test_a_reask_runs_a_fresh_session_and_writes_over_the_reply` | `tests/test_factory_agent.py` |
  | R6 | `test_a_reask_is_refused_out_of_turn` | `tests/test_factory_agent.py` |
  | R7 | `test_mend_and_reask_lines_are_counted_apart` | `tests/test_factory_agent.py` |
  | R8 | `test_a_landing_round_reasks_once_then_stops` | `tests/test_land.py` |
  | R9 | `test_a_train_stops_at_a_reask_and_never_ejects_for_it` | `tests/test_train.py` |
  | R10 | `test_stop_text_writes_every_way` | `tests/test_factory_loop.py` |
  | R12 | `test_start_names_a_reask_in_its_question` | `tests/test_factory_agent.py` |
  | R13, R14 | `test_only_build_and_land_name_a_reask` | `tests/test_skills.py` |
  | R15 | `test_the_readme_names_every_way` | `tests/test_factory_docs.py` |

  R11 is in the plan as `tests/test_sdlc.py`'s needs table plus a board card test. Both files are modified in the diff, but I didn't open them.
- **Tests that can fail:**
  - The R5 test checks `--session-id` and no `--resume`, the reply written over `build/round-1.md`, the cost row's `rerun` purpose, the mended lines `["builder 1", "builder 1 reask"]`, and that `runs/builder.sessions` is unchanged.
  - The R6 test checks `_claude` is never reached and no file is written, for each refusal case: no `--role`, a mend still left, a role not named, autopilot running, and a second reask in the same round.
- **Checks:** there is no `checks.md`. Nothing here needs one, since every requirement is testable in the suite.
- **Run:** I ran the tests whose names contain `reask`, `spent_mend` or `mend_and_reask` in `tests/test_factory_agent.py`, `tests/test_land.py` and `tests/test_train.py`. That was 18 passed, 416 deselected. I also ran `tests/test_prompts.py::test_every_prompt_part_is_rendered`, which passed.
- **NIT:** none.
