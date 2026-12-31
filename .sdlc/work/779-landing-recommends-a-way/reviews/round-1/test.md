VERDICT: PASS

Every requirement has a test that fails without it, and the checks hold up. I found nothing to change.

**Coverage by requirement**
- **R1:** the rewritten `test_a_qualifying_account_is_offered_the_direct_answer` asserts the dialog `[yes, land directly, yes, yes, with a change, show the details]` and `typed == [leave one out, no]`. It fails if `yes, land directly` isn't first.
- **R2:** `test_the_pull_request_stays_first_for_one_change_or_an_unchecked_base` runs the three cases the spec names. They are one change, no `[commands] check`, and one change with no check. Each asserts today's dialog order. Each also asserts the recommendation sentence and that `Recommended:` is absent from `details`.
- **R3, R4, R5:** `test_the_opening_recommends_one_answer_and_says_why` is parametrized over 1 or 2 changes, with and without the local check, and with and without named checks.
  - It asserts the exact sentence right after `DIRECT_SHORT`, and that `Yes proposes <n> change…` still opens the line.
  - It asserts exactly one `Recommended:` and that none of the other five sentences appears.
  - It asserts `Recommended:` is absent from the long question.
- **R6:** the `endswith` assertion on `details` is unchanged. A `Recommended:` absence assertion is added.
- **R7:** `test_the_question_is_today_s_unless_direct_is_offered` and its `TODAY` fixtures are untouched. `Recommended:` can only be added inside the `offered` branch.
- **R8:** `test_the_count_is_the_batch_the_question_names` covers `land-check 001 002` (direct) and `land-check 001` (pull request). `test_the_count_is_after_the_batch_limit` covers `[land] batch = 1`.
- **R9:** `test_a_one_change_question_records_the_offer_too` asserts `direct: true` for one change, with and without a check. The `--way direct` and `DIRECT_JOINS` tests are untouched.
- **R10:** the `checks.md` section greps for whitespace-tolerant tokens, so a rewrap can't break it. It also asserts the host's timings are absent. `build/land-accept.md` shows attempt 1 failed with exit 1 and attempt 2 passed.

**Test run:** the gate record `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, scope round, exit 0). I ran `uv run --group dev pytest tests/test_land_direct_train.py -q -n 2` in the foreground: 51 passed.

## Notes
- The direct case with no `pr_gate` is covered. The direct case with `pr_gate`, and the unchecked case with `pr_gate`, are covered by the R3/R4 parametrization.
- The tests call `land_short` and `land_question` directly for R3 to R5, and `cmd_land_check` for R1, R2, R8 and R9. That is the right level, and nothing mocks the change's own functions.
- NIT: tests/test_land_direct_train.py:305: `_dialog` and `TODAY_DIALOG` sit between tests, and `RECOMMENDED` is defined after the test that uses it. It works only because the lookup happens at call time. {style S low}
