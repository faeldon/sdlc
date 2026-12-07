Round 3 is built and the tests it touches pass. It answers the escalation's one open call, D3: acceptance checks that already passed on the build as it stands no longer count as a risk signal at the landing. D1 and D2 came back confirmed as built, so they needed no work. The script runs the whole gate itself after this report.

## Slices built

**One slice: D3, no signal for checks that passed.**
- **Code:** `land_signals()` in `plugins/factory/scripts/landing.py` now counts only the checks `land_parts()` did not mark `passed`. Before, it counted every check in `checks.md`. A batch whose only signal was its passed checks can now approve itself under `[land] auto`. The train still runs the checks again on the stacked commit. A check that failed, was held, or went stale still raises "acceptance checks to run: n", so that landing works as it does today.
- **Docs:** the land skill's list of signals, `docs/REFERENCE.md`, the factory README and `AGENTS.md` now say passed checks carry no signal.

## Tests

- **New:** `test_checks_passed_on_the_build_as_it_stands_are_no_signal` (`tests/test_land.py`), run once with a passing check and once with a failing one.
  - **Passing check:** `land-check` gives no checks signal, the batch is `clear`, and the check shows `passed`.
  - **Failing check:** the signal is still there and the batch is not clear.
  - **Red first:** the passing case failed before the fix because the signal was still raised.
- **Updated:** `test_every_signal_has_a_kind` (`tests/test_autopilot.py`) replaces `land_parts()` with a stand-in, which had no `checks` part. The signal now reads that part, so the stand-in carries one unpassed check, as the real function would give.

## Runs

- Docs, skills, feature map and module pins, plus the signal-kind test: 651 passed.
- Landing signal tests in `tests/test_land.py`, including the new test and R11/R12: 10 passed, 151 deselected.
- Ruff check and format on the three changed Python files: clean.
- **Earlier runs, not cited:**
  - A first combined run of `tests/test_land.py` and the pins had one failure, the old stand-in above; the rest of that run passed (811).
  - `tests/test_autopilot.py` with `tests/test_train.py` then passed (332 passed, 1 skipped, exit 0). That run passed its foreground timeout and finished in the background, so it is not in the Evidence section.

## plan.md and notes.md

- **plan.md:** work-order step 10 gains a round-3 note on D3, and the Tests section names the new test.
- **notes.md:** the item about REFERENCE.md calling every counted accept attempt "a stop for the person" is still open. The approver has already proposed filing it as a bug.

One thing for you at the landing: the security reviewer's Medium finding, carried in the approver's decision. It concerned a read-only check whose output lands in `build/land-accept.md` before your yes. With D3, such a batch can now approve itself, so no one may see that output before it is committed. D1 and D3 together decided this trade-off, so I raised no new decision.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_modules.py tests/test_autopilot.py::test_every_signal_has_a_kind
$ uv run --group dev pytest -q tests/test_land.py -k "test_checks_passed_on_the_build_as_it_stands_are_no_signal or test_a_change_with_acceptance_checks_or_undone_items or test_a_failed_held_or_stale_precheck or test_land_question_says_checks_passed or test_nits_to_file_keep_the_gate_the_persons or test_a_red_base_is_a_signal"
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_autopilot.py
