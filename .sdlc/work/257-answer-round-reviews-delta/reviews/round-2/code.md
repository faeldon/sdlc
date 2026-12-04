VERDICT: PASS

Both findings kept from round 1 were addressed by the rework.

- **`ui`/`ux` rule (R3):** `test_the_ui_reviewers_join_an_answer_round_by_its_delta` sets `[ui]` on the base branch. It runs one answered round whose delta is `web/page.html`, where `missing` holds `ui` and `ux`. It runs another whose delta is `src/b.py`, where it holds neither. Both cases assert the round is narrowed and leaves out security. Round 1 touches `web/` in both cases, which is what settles it. That setup is valid, because the UI reviewers ran round 1. Removing the `UI_REVIEWERS` branch from `answer_round()` would fail the on-paths case.
- **Round N-1 before `first` (R4):** `test_an_answer_round_starting_a_restart_reviews_in_full` builds a restart's own round with an answer added to it. It asserts `first == 4`, the whole list, and the reason `round 3 isn't a settled round of this run`. That exercises the `n - 1 < first` clause, not only `complete`.

I ran 50 tests from `tests/test_factory_loop.py`, selected with `-k "answer or restart_round or ui"`, and all passed. I did not run the gate, and read `build/round-2.gate.md` for its result.

## Notes
- NIT: plugins/factory/scripts/factory.py:1812: `{r["round"] for r in rounds} | {build_round(folder)} - {0}` parses as `A | (B - {0})`. It works only because round 0 never exists in `rounds`. Parenthesising it would show the intent. {style S low}
- Done well: `_answered_round` and the parametrized `test_an_answer_round_reviews_in_full_when_in_doubt` cover each fail-safe branch with the exact `why` string. The new tests don't rely on helper internals.
- Ran: `pytest tests/test_factory_loop.py -k "answer or restart_round or ui"`, 50 passed.
