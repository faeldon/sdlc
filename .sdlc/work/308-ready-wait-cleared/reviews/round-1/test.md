VERDICT: CHANGES

- CHANGE: tests/test_land.py: R7 says checks run only when every command is read-only, but every `precheck` test has a single check, so a `cmd_precheck()` that judged only the first (`checks[:1]`) would pass them all and run an off-list command unattended; add a `checks.md` with a read-only check first and `touch <marker>` second, and assert it is held, naming the second, and the marker is absent
- CHANGE: tests/test_land.py: R7's "or the checks can't be read, it runs nothing" has no test, and dropping `held = unread` in `cmd_precheck()` fails none; add a `checks.md` that preflight reports a problem for (a `## ` section with no command block), and assert a held attempt with that problem, exit 0, no `runs/ready-waits.jsonl` row
- CHANGE: tests/test_land.py: in `test_precheck_refuses_outside_stage_build`, `record.unlink()` followed by `assert not record.exists()` can't fail, so R7's "writes nothing" is unproved for `build/land-accept.md`; assert the record is absent after each of the first three refusals, and that the unvouched record's text is unchanged after the fourth, before removing it
- CHANGE: tests/test_land.py: R11's third part, that the land skill's Step 3 runs `accept` only for checks not `passed`, has no test or check, so reverting that edit in `plugins/factory/skills/land/SKILL.md` fails nothing; add an assertion on Step 3's text using `LAND_SKILL`, joining its lines and squeezing spaces and looking for the short token ``not `passed` ``

## Notes

- NIT: tests/test_archive.py:2495: `HAND_GATE` has one attempt, so R3's "sum of `Waited:` over the attempts" would pass if only the last were read; add a second attempt that splits the 240 seconds {tests S low}
- NIT: tests/test_land.py:2065: the `failed` case of `test_a_failed_held_or_stale_precheck_lands_as_today` never asserts that `precheck` recorded `FAIL`, so it would still pass if `false` were held instead; assert the verdict for each case {tests S low}
- NIT: tests/test_skills.py:2370: nothing pins R9's Step 4 wording (checks passed, failed or held and why) in the build skill {tests S low}

**Requirement map**

| Requirement | Test | State |
|---|---|---|
| R1 | `test_ready_split_parts_sum_to_ready_wait` | Covers overlaps, clipping, the slot cap and an empty window |
| R2 | `test_lead_trailer_writes_the_split_after_ready_wait` | Covered |
| R3 | `test_close_splits_a_factory_changes_ready_wait`, `test_no_split_without_events_or_by_hand` | Covered; each guard has a case that would fail without it |
| R4 | `test_train_begin_and_end_are_logged`, the pin in `tests/test_modules.py` | Covered |
| R5 | `test_ready_causes_share_only_changes_with_the_split` | Covered |
| R6 | `test_a_pass_recorded_at_build_is_current_at_test` | Covered |
| R7 | the three `precheck` tests | Gaps in the first three changes above |
| R8 | `test_verdicts_names_precheck_before_handback` | Covers stale and unvouched records |
| R9 | `test_build_question_names_the_precheck`, `test_the_build_skill_handles_every_step_verdicts_names` | Covered |
| R10 | `test_autopilot_takes_precheck`, `test_land_batch_skips_a_current_pass` | Covered |
| R11 | `test_land_question_says_checks_passed` | Skill step uncovered (fourth change) |
| R12 | `test_a_failed_held_or_stale_precheck_lands_as_today` | Covered across four cases |
| R13 | the existing feature-map and docs tests | Covered as the spec states |

- **Checks file:** the change has no `checks.md`, so there was none to judge.
- **Gate:** `build/round-1.gate.md` reads `GATE: PASS`, `./check.sh`, exit 0, 353.7s. Its last 80 lines don't include the pytest count, so I can't quote one.
- **Tests I ran:** `uv run --group dev pytest -q -p no:cacheprovider` on `test_precheck_refuses_outside_stage_build`, `test_precheck_holds_a_check_off_the_list` and `test_a_failed_held_or_stale_precheck_lands_as_today` in `tests/test_land.py`: 6 passed. The mutation claims above come from reading the code; I didn't run them.
