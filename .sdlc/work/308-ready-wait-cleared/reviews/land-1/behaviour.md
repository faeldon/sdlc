VERDICT: PASS

The rebased change does what the spec describes on the paths I ran, and both resolved conflicts hold both sides' entries.

I ran the real `precheck`, `land-check`, `train --begin`, `land` and `land --close` functions in scratch repos:

- **Checks cleared early:** a read-only check ran and recorded `PASS`. `land-check` was then clear, with the check marked `passed`.
- **Landing question:** it read `its acceptance checks passed as shown, and run again as stacked`.
- **Train log:** it got a `began` row, then a row with `began` and `ended`.
- **Wait split:** with an approver run time and a transcript present, the `Close` commit carried `ready_wait=20 wait_checks=0 wait_asked=0 wait_train=0 wait_slot=0 wait_rest=20`. The five parts add up to `ready_wait`. The checks and the train took only seconds, so they round to 0 minutes.
- **No split without transcripts:** the `Close` commit had no `wait_*` fields, as R3 says.
- **Merged conflict:** `factory.py --help` lists both `urgent` and `precheck`, and `tests/test_modules.py` passes.

## Notes

- **`checks.md`:** this change's folder has none, so there are no acceptance checks to predict.
- **`verdicts` in my scratch repos:** it answered `stop` because the test fixture's build report has no evidence record. The `precheck`-before-`handback` step therefore rests on `test_verdicts_names_precheck_before_handback`, which passed.
- **Held check:** one scratch run also showed `touch made.txt` held with nothing run. That script was later overwritten, so the evidence for this is `test_precheck_holds_a_check_off_the_list`.
- **Whole suite:** I did not run it. `build/land-1.gate.md` records `./check.sh` as PASS on this build.
- **Not run:** a real factory build or autopilot run with agents, since those need paid sessions.

## Evidence

$ HOME=<tmp>/tmp.KNVHDDfGJy/home2 PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.KNVHDDfGJy/e2e.py
$ HOME=<tmp>/tmp.w5UjDIN8RS/home2 PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.w5UjDIN8RS/split.py
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py tests/test_metrics.py::test_ready_split_parts_sum_to_ready_wait tests/test_metrics.py::test_lead_trailer_writes_the_split_after_ready_wait tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait tests/test_archive.py::test_no_split_without_events_or_by_hand tests/test_retro.py::test_ready_causes_share_only_changes_with_the_split tests/test_land.py::test_a_pass_recorded_at_build_is_current_at_test tests/test_land.py::test_precheck_runs_read_only_checks_and_marks_no_landing tests/test_land.py::test_precheck_holds_a_check_off_the_list tests/test_land.py::test_precheck_refuses_outside_stage_build tests/test_land.py::test_land_question_says_checks_passed tests/test_land.py::test_a_failed_held_or_stale_precheck_lands_as_today tests/test_train.py::test_train_begin_and_end_are_logged tests/test_autopilot.py::test_autopilot_takes_precheck tests/test_autopilot.py::test_land_batch_skips_a_current_pass tests/test_factory_loop.py::test_verdicts_names_precheck_before_handback
$ uv run --quiet --script plugins/factory/scripts/factory.py --help
