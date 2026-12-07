VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/landing.py:558: a change that is shipped but not committed still shows its checks as `passed` after `checks.md` is edited and not run. After a passed `precheck` and a refused commit, I changed the check to `false`. `land-check` showed `passed: true`, no signals and `clear: true`. `land 001 --by auto` then committed with `Sdlc-Landed: by=auto`, and the train's next step was `close`, so the new command never ran. R12 says a record is stale when `checks.md` changed since it, and its checks then show unpassed. Fix: while the commit has failed, still require `checks.md` and the build to match what the `PASS` ran on (for example, `accept_build()` keeps giving the uncommitted digest while `_commit_failed()`; I haven't tried this). Add a test that edits `checks.md` after the refused commit, runs no `accept`, and expects the checks unpassed and `auto` refused.

## Notes

**The change kept last round is fixed.** After a refused commit, a failing `accept` now shows the checks unpassed, raises `acceptance checks to run: 1` and refuses `auto`. A later passing `accept` clears it, and `auto` commits. A plain rerun after a refused commit still commits as `by=auto`.

The CHANGE above is a different case from that one: nothing is run after the edit, so the latest attempt is still the old `PASS`.

**Tests and gate.**
- The selected precheck and landing tests, together with `tests/test_factory_loop.py`, passed (35).
- The spec's named tests for R1–R5, R8 and R10 passed (9).
- The whole suite's result is the gate record `build/round-5.gate.md`, which is green. I didn't run it again.

**`checks.md`.** This change has none, so there is no acceptance check to predict.

**`verdicts` printing `stop` in my scratch repos.** This comes from the test fixture, which has no builder evidence record, not from the change. `test_verdicts_names_precheck_before_handback` covers the `precheck` step.

**Not run end to end.** I didn't run close's `wait_*` split or the retrospective's shares by hand. The rework didn't touch them, and I relied on their named tests.

## Evidence

$ PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/b308.km2i1I/e2e.py "$PWD" /tmp/b308.km2i1I
$ PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/b308.km2i1I/stale.py "$PWD" /tmp/b308.km2i1I
$ cd <path-to-clone> && PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev pytest -q -p no:cacheprovider -n 8 tests/test_land.py -k "precheck or checks or refused_commit or unvouched_pass or pass_recorded or auto_landing or commit_failed" tests/test_factory_loop.py
$ cd <path-to-clone> && PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev pytest -q -p no:cacheprovider -n 8 tests/test_metrics.py::test_ready_split_parts_sum_to_ready_wait tests/test_metrics.py::test_lead_trailer_writes_the_split_after_ready_wait tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait tests/test_archive.py::test_no_split_without_events_or_by_hand tests/test_retro.py::test_ready_causes_share_only_changes_with_the_split tests/test_train.py::test_train_begin_and_end_are_logged tests/test_autopilot.py::test_autopilot_takes_precheck tests/test_autopilot.py::test_land_batch_skips_a_current_pass tests/test_factory_loop.py::test_verdicts_names_precheck_before_handback
