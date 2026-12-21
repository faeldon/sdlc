VERDICT: PASS

Every requirement from R1 to R11 has code and a test, or the check the spec names for it. The change passes all four passes. The round gate (`build/round-1.gate.md`) is green, and the 28 tests in `tests/test_acceptance.py` pass when run on their own.

## Notes
- NIT: skills/ship/SKILL.md:153: the edited sentence now runs to about 130 columns, well past the file's usual wrap, so rewrap it. {style S low}
- NIT: plugins/factory/scripts/landing.py:630: `warnings_by_check()` matches a warning to its check by string prefix, and a check can't be told apart from another whose name continues it. Longest-name-first matching covers this, so it is fine today. Having `acceptance()` carry the check's name in each warning's dict would make the match safe by construction. {robustness M low}
- Done well:
  - `SDLC_BASE` is set or removed in one place. The script's value always wins over an inherited one.
  - `--base` is refused before any check runs when it isn't an ancestor of `HEAD`.
  - `accept_base()` reads the train's state through `train.train_names()`, and `sdlc.py` never reads it.
  - The warning goes through `acceptance()`'s one reader and never refuses a check.
- I ran only `tests/test_acceptance.py`, named and in the foreground. I did not run the gate.
- I read the code for R4, R5, R7 and R8 and their tests in `tests/test_train.py`, `tests/test_land.py` and `tests/test_prompts.py`, but did not run them. The round gate vouches for their results.
