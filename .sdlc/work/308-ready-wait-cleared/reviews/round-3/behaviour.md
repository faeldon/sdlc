VERDICT: PASS

## Notes

**End to end, running `factory.py` in scratch repos:**
- **Passed check (D3):** `precheck` ran it and recorded `PASS` with `By: precheck`. `land-check` showed it as passed, gave no signals, was `clear`, and used the clause "its acceptance checks passed as shown, and run again as stacked". `train --begin --by auto` and `train --run` then landed and closed the change as `Sdlc-Landed: by=auto`. The train log holds the begin row and the begin-and-end row, and `runs/ready-waits.jsonl` holds the `checks` row.
- **Failed check, held check, and `checks.md` edited after a pass:** each showed the check as unpassed, raised "acceptance checks to run: 1" and kept today's wording. `land --by auto` refused each one.

**One thing to know at the landing (not raised as a change):**
- In `forge.py` I replaced a held record with a hand-written `PASS` carrying the current build digest. `land-check` showed the check as passed, with `clear: true` and `auto: true`, and `train --begin --by auto` began. `land-check` does not ask whether the record is vouched.
- `land --by auto` then refused: "build/land-accept.md isn't a record the script wrote". Nothing landed on the forged record, but the landing's summary can call it passed until that refusal.
- The case labelled `forged` in `e2e.py` did not actually forge a pass; it behaved as a held check. The forged result rests on `forge.py` alone.

**"Run again as stacked":** in the one-change train on an unmoved base, the landed accept record holds only `precheck`'s attempt. In `landing.py`, the further `accept` run belongs to a landing round, for a change that was rebased. I did not run a moved-base train, because its landing review would start paid agent sessions.

**`checks.md`:** the change has none, so there is no check to predict.

**Not shown end to end:**
- **`verdicts`:** it stopped on my scratch fixture, which has no build evidence record. The order of `precheck` then `handback` rests on its named test, which passes.
- **The split:** the closed scratch change's `Sdlc-Lead` has neither `ready_wait` nor any `wait_*` field, so it says nothing about the split. The split at close, the case with no events and the retrospective's cause shares rest on their named tests, which pass.

**Suite:** the round's gate record, `build/round-3.gate.md`, is green, and I did not run the suite again. The pre-existing point about the train's own `accept` runs and REFERENCE.md's "a stop for the person" is already in `notes.md`.

## Evidence

$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour308r3.Mfa1uQ/e2e.py "$PWD" /tmp/behaviour308r3.Mfa1uQ
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour308r3.Mfa1uQ/forge.py "$PWD" /tmp/behaviour308r3.Mfa1uQ
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_land.py::test_checks_passed_on_the_build_as_it_stands_are_no_signal tests/test_land.py::test_land_question_says_checks_passed tests/test_land.py::test_a_failed_held_or_stale_precheck_lands_as_today tests/test_land.py::test_a_pass_recorded_at_build_is_current_at_test tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_autopilot.py::test_autopilot_takes_precheck tests/test_autopilot.py::test_land_batch_skips_a_current_pass tests/test_factory_loop.py::test_verdicts_names_precheck_before_handback tests/test_factory_depth.py::test_build_question_names_the_precheck tests/test_train.py::test_train_begin_and_end_are_logged tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait tests/test_archive.py::test_no_split_without_events_or_by_hand tests/test_retro.py::test_ready_causes_share_only_changes_with_the_split tests/test_metrics.py::test_lead_trailer_writes_the_split_after_ready_wait tests/test_metrics.py::test_ready_split_parts_sum_to_ready_wait tests/test_modules.py::test_the_ready_wait_records_names_stay_pinned
