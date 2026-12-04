- KEPT: test: C1: tests/test_factory_loop.py: nothing tests the `ui`/`ux` branch of `answer_round()`. I found no test in `tests/` that drives it. Without one, dropping the branch leaves the suite green.
- KEPT: test: C2: tests/test_factory_loop.py: the `n - 1 < first` arm of the "settled in this run" rule has no test. `_unsettled` only covers an uncomplete round N-1. The restart test (`test_a_restart_round_reviews_in_full`) gets a full review because a restart round has no answered record, so it never reaches that rule.

## Notes
I ran nothing. I read `answer_round()` in `factory.py` and `tests/test_factory_loop.py`, and grepped `tests/` for `UI_REVIEWERS` and `ux`. I did not read the gate record.
