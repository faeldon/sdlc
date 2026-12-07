VERDICT: CHANGES

- CHANGE: scripts/factory_records.py:1109: the retrospective's `accept_stops` counts every attempt in `build/land-accept.md`, so it now counts `precheck`'s attempts too, including a held one that ran nothing. `docs/REFERENCE.md:1578` says each of those attempts is "a stop for the person", and the report prints them as "Accept stops". In a scratch repo, a held `precheck` and a passed one each left 1 counted attempt, with no landing step and no prompt. Count only the landing's attempts (leave out held ones and `precheck`'s runs), with a test, and keep REFERENCE's sentence true.

## Notes

**What worked end to end**, running `factory.py` in scratch repos:
- **Passing check:** `precheck` ran a read-only check and recorded `PASS`. It wrote no `land-step.md` or `land-times.jsonl`. After `stage test`, `land-check` marked the check `passed`, showed "(passed on the build as it stands)" and asked "its acceptance checks passed as shown, and run again as stacked".
- **Check off the read-only list:** `python3 -c pass` was held with the reason and recorded as `ACCEPT: HELD`. The landing question kept today's wording.
- **Train log:** `train --begin 001 --by person` followed by `train --stop` logged the begin row, then the begin and end row.

**`checks.md`:** the change has none, so there is no check to predict.

**What I couldn't show end to end:**
- `verdicts` in my scratch fixture stopped on a missing builder evidence record, which the fixture never writes. For the `precheck` step name I relied on `test_verdicts_names_precheck_before_handback`.
- I did not run a full `close` with real transcripts or a full retrospective report. The split and the cause shares rest on their named tests.

**Rerun for evidence:** the scratch script is now a file and I cite its run. The separate train script from my earlier reply is folded into it.

**Suite:** the round's gate record, `build/round-1.gate.md`, is green. I did not run the suite again.

**Already in the ledger:** `land-check` still signals "acceptance checks to run: 1" for a passed check. That is open default D3, so I haven't raised it.

## Evidence

$ uv run --group dev python /tmp/behaviour308.xwDEJu/e2e.py "$PWD" /tmp/behaviour308.xwDEJu
$ uv run --group dev pytest -q -n 4 tests/test_metrics.py::test_ready_split_parts_sum_to_ready_wait tests/test_metrics.py::test_lead_trailer_writes_the_split_after_ready_wait tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait tests/test_archive.py::test_no_split_without_events_or_by_hand tests/test_retro.py::test_ready_causes_share_only_changes_with_the_split tests/test_train.py::test_train_begin_and_end_are_logged tests/test_factory_loop.py::test_verdicts_names_precheck_before_handback tests/test_autopilot.py::test_autopilot_takes_precheck tests/test_autopilot.py::test_land_batch_skips_a_current_pass tests/test_factory_depth.py::test_build_question_names_the_precheck
$ grep -rn "accept_stops\|acceptance step\|accept stops\|accept steps\|Accept stops" scripts docs tests guide skills
