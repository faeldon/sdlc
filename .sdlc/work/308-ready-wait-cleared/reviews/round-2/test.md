VERDICT: PASS

## Notes

All the changes kept for this round were made. I found no new problem in the reworked paths that needs a change.

- **Precheck attempts and accept stops:** `precheck` attempts carry `By: precheck` and `landing_accepts()` leaves them out. `test_a_precheck_attempt_is_no_accept_stop` covers a run attempt and a held one, each followed by a landing attempt, and expects `accepts == 1`.
- **Rounding:** the split is now rounded cumulatively, and the three 40-second case is in `test_lead_trailer_writes_the_split_after_ready_wait`.
- **`precheck` tests:** new tests cover an off-list second check and an unreadable `checks.md`. The refusal test now asserts that nothing is written.
- **Land skill Step 3:** `test_the_land_skill_runs_accept_only_for_checks_not_passed` pins the wording.
- **Docs:** the two factory README edits and the two REFERENCE.md edits are in the diff.
- **Lost train end:** the new `train_spans()` handling has its own case in `test_train_begin_and_end_are_logged`.

The change has no `checks.md`, so there are no checks to judge.

**Gate:** `build/round-2.gate.md` records `GATE: PASS` for `./check.sh`, exit 0, tree unchanged. The record keeps only the last 80 lines of output, which don't include the test count.

**Tests I ran, in the foreground:**
- `pytest tests/test_land.py -k "precheck or land_skill_runs_accept or land_question_says or pass_recorded_at_build"`, with the `lead_trailer` test also named: 14 passed, 139 deselected.
- `test_lead_trailer_writes_the_split_after_ready_wait`, `test_train_begin_and_end_are_logged` and `test_the_ready_wait_records_names_stay_pinned`: 3 passed.

The three nits from round 1 are still true:

- NIT: tests/test_archive.py:2495: `HAND_GATE` has one attempt, so R3's "sum of `Waited:` over the attempts" would pass if only the last were read; add a second attempt that splits the 240 seconds {tests S low}
- NIT: tests/test_land.py:2065: the `failed` case of `test_a_failed_held_or_stale_precheck_lands_as_today` never asserts that `precheck` recorded `FAIL`, so it would still pass if `false` were held instead; assert the verdict for each case {tests S low}
- NIT: tests/test_skills.py:2370: nothing pins R9's Step 4 wording (checks passed, failed or held and why) in the build skill {tests S low}
