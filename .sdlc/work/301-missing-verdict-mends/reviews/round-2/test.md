VERDICT: PASS

## Notes

This is my first round on the change, so I reviewed all of it. It is Tier 1, so I mapped the four Outcome bullets in `intent.md`, plus D1's `add it here`, to tests.

| Requirement | Test that would fail without it |
|---|---|
| A reviewer reply with no verdict goes `mend`, `reask`, `hand` | `test_a_reviewer_s_missing_verdict_is_mended_then_reasked_then_handed` |
| An approver reply with a late or missing decision takes the same steps | `test_an_approver_s_late_decision_is_mended_then_reasked_then_handed` |
| The mend says what was found and records its cause | `_ladder` checks the prompt words, resumed or fresh session, and `verdict-lines` or `decision-lines`; golden cases `mend-no-verdict` and `mend-no-decision` pin the full text |
| A missing reply file is still `missing` | Existing loop tests: `loop_state()` now asks about every reviewer and `decision.md`, so treating an absent file as unread would change their results |
| Other stops keep their way | `test_a_stop_names_its_way`, where `VERDICT: CHANGES` with no change listed is still `rerun` |
| D1: the landing takes the same steps | `test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped` covers `mend`, the resumed session and its words, `reask` in a fresh session, then a stop naming `/sdlc:ship 001` |

- **Changed assertions:** the old `rerun` and `stop` expectations that now read `mend` match the new behaviour. `test_a_stop_names_its_way` still has a real `rerun` case.
- **Landing finding F1:** the new stop sentence for `mend` is wording only, and the two board fixtures were updated to match it.
- **Acceptance checks:** the change folder has no `checks.md`.
- **Gate:** `build/round-2.gate.md` records PASS (`./check.sh`, exit 0, tree unchanged). The output it keeps shows no test count. I did not run the whole suite.
- **Tests I ran:** 102 passed. These were the two new ladder tests, the new landing test, `test_an_approver_s_disagreeing_decisions_are_mended_by_the_approver`, `test_a_landing_verdict_that_disagrees_is_mended`, `test_a_stop_names_its_way` and all of `tests/test_prompts.py`:

`uv run --group dev pytest -q -p no:cacheprovider <those six tests> tests/test_prompts.py`

I did not run them against the old code. The round-1 behaviour check saw both ladder tests fail on `main`, and the round-2 builder reports that the landing test read `stop` before the fix.
