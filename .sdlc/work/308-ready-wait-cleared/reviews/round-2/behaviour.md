VERDICT: PASS

## Notes

**End to end, running `factory.py` in scratch repos:**
- **Passing check:** `precheck` recorded `PASS`, marked `By: precheck`. `land-check` showed the check as passed and asked "its acceptance checks passed as shown, and run again as stacked".
- **Failing check:** `precheck` recorded `FAIL` and exited 0. The landing question kept today's wording.
- **Check off the read-only list:** `precheck` held it with the reason and ran nothing. The board's verdict reader gave none.
- **Landing step and accept stops:** `precheck` wrote no `land-step.md` or `land-times.jsonl` and counted as 0 accept stops in all three cases. A landing `accept` after the held one counted 1.
- **Train log:** `train --begin` then `train --stop` logged a begin row, then a row with both begin and end.
- **Split rounding:** the case from round 1 now writes 1, 0, 1, 0, 0 for `ready_wait=2`. In 100,000 random splits, none had a negative field or failed to add up to `ready_wait`.

**Kept changes from round 1:** the rework made them.
- The runs above confirm the accept-stops count and the rounding.
- The named `precheck` tests and the land skill's Step 3 test pass.
- The README and REFERENCE edits are in the diff.

**`checks.md`:** the change has none, so there is no check to predict.

**Not shown end to end:** I did not run a real `close` with transcripts, a full retrospective report or the `verdicts` step from the command line. Those rest on their named tests, which pass.

**Suite:** the round's gate record, `build/round-2.gate.md`, is green. I did not run the suite again.

**Already in the ledger:** open default D3 covers `land-check` still signalling checks to run after they passed, so I haven't raised it.

## Evidence

$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour308r2.nvAfpC/e2e.py "$PWD" /tmp/behaviour308r2.nvAfpC
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_land.py::test_a_precheck_attempt_is_no_accept_stop tests/test_land.py::test_precheck_holds_every_check_not_just_the_first tests/test_land.py::test_precheck_holds_checks_it_cant_read tests/test_land.py::test_precheck_refuses_outside_stage_build tests/test_land.py::test_the_land_skill_runs_accept_only_for_checks_not_passed tests/test_metrics.py::test_lead_trailer_writes_the_split_after_ready_wait tests/test_train.py::test_train_begin_and_end_are_logged tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait tests/test_retro.py::test_ready_causes_share_only_changes_with_the_split tests/test_factory_loop.py::test_verdicts_names_precheck_before_handback
$ git diff -- plugins/factory/README.md docs/REFERENCE.md plugins/factory/skills/land/SKILL.md
