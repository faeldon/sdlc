VERDICT: PASS

## Notes

- NIT: plugins/factory/skills/build/SKILL.md:719: the new `precheck` paragraph has a line well past the wrap width of its neighbours {style S low}

**Kept changes.** The rework made all eleven.
- **Accept stops:** both `precheck` paths write `By: precheck`, and `landing_accepts()` leaves those attempts out. The REFERENCE.md sentence about stops is true again.
- **Rounding:** the `wait_*` minutes are now rounded cumulatively, so the five can no longer exceed `ready_wait`.
- **Tests:** the four requested cases are in `tests/test_land.py`: a second off-list check, unreadable checks, the "writes nothing" refusals and the land skill's Step 3.
- **Docs:** the two factory README edits and the two REFERENCE.md edits are in.
- **Handed nit:** `train_spans()` now ends a train whose end row was lost at the next train's start.

**Done well.** The `By: precheck` test runs a real `precheck` and then a real landing `accept`, for both the held and the run case. It checks the count through `pipeline_counts()`, the reader the retrospective uses, not only the marker text.

**Gate.** `build/round-2.gate.md` records `./check.sh` as PASS, exit 0. I didn't rerun it, and the tail I read shows no test count.

**Tests I ran**, in the foreground, 5 passed:
- `tests/test_land.py::test_a_precheck_attempt_is_no_accept_stop` (both cases)
- `tests/test_land.py::test_the_land_skill_runs_accept_only_for_checks_not_passed`
- `tests/test_metrics.py::test_lead_trailer_writes_the_split_after_ready_wait`
- `tests/test_train.py::test_train_begin_and_end_are_logged`
