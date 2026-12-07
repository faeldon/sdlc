VERDICT: PASS

## Notes

**Conflict resolution in the code:** against the commit this round rebased onto, `HELP_ORDER` only gains `precheck`. `RECORD_NAMES` and `RECORD_FILES` in `tests/test_modules.py` only gain this change's entries, so nothing main added there was dropped. `conflicts.md` also lists `AGENTS.md`, `docs/REFERENCE.md`, the factory README and the build skill; I did not check those prose merges line by line.

**Requirement coverage:** each of R1–R12 still has a test on the merged tree that would fail without it.

| Requirement | Test |
|---|---|
| R1, R2 | `test_ready_split_parts_sum_to_ready_wait`, `test_lead_trailer_writes_the_split_after_ready_wait` |
| R3 | `test_close_splits_a_factory_changes_ready_wait`, `test_no_split_without_events_or_by_hand` |
| R4 | `test_train_begin_and_end_are_logged`, `test_the_ready_wait_records_names_stay_pinned` |
| R5 | `test_ready_causes_share_only_changes_with_the_split` |
| R6 | `test_a_pass_recorded_at_build_is_current_at_test` |
| R7 | the `test_precheck_*` tests in `tests/test_land.py` |
| R8 | `test_verdicts_names_precheck_before_handback` |
| R9 | `test_build_question_names_the_precheck` |
| R10 | `test_autopilot_takes_precheck`, `test_land_batch_skips_a_current_pass` |
| R11, R12 | `test_land_question_says_checks_passed`, `test_a_failed_held_or_stale_precheck_lands_as_today`, `test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed` |

R13 rests on the existing doc pins, which the gate ran.

**Earlier test nits:** the three from round 6 are already recorded, so I haven't raised them again.

**Checks:** the change folder has no `checks.md`, so there were none to judge.

**The run**
- **Gate:** `build/land-1.gate.md` records `GATE: PASS` for `./check.sh`, exit 0, tree unchanged. I found no test count in the record.
- **My run:** I ran 19 named tests with `uv run --group dev pytest -q -n 4`, in the foreground: 22 passed, counting parametrized cases. They were the tests in the table, apart from some of the `test_precheck_*` ones, plus `test_every_shared_name_is_the_factorys`.
