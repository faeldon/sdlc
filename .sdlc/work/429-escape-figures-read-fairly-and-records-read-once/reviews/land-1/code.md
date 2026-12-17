VERDICT: PASS

The landing gate (`build/land-1.gate.md`) is green on the rebased tree. I read the diff against the spec and ran no tests myself.

## Notes
- **Correctness:**
  - R1 and R2: `by_close`, `older` and `unplaced` sit beside `rate.window`, so `window_rate()`, `previous` and `trend` are untouched.
  - R5 and R6: `_version_rates()` applies the 28-day horizon and puts a younger version in `not_yet`.
  - R7: `_names()` matches ids with word boundaries, so `F1` doesn't match `F10`, and returns null when a bug's text can't be read.
  - R8: a fixed bug's text is read from the register at its fixing change's own commit.
  - R11 and R12: `git_memo()` serves the main thread only, empties on exit, and `git_memo_off()` wraps the host command.
- **Moved call:** `_release_of` now runs after the passes that read each change's records once. That is deliberate, because tags and the working tree empty the memo.
- **Conflict resolution:** the three resolved files (`scripts/retro.py`, `tests/test_bugs.py`, `tests/test_retro.py`) keep both sides' sections in the order `land-1.md` states.
- **Tests:** the classifier copy is pinned by a parametrized test in `tests/test_factory_eval.py`. The spec's R4 says the pinned tests pass unedited. Decision D1, settled by the approver, edited three tests to add keys only.
- **Not shown:** the 53 → 42 git-process figure in D3 comes from the builder's notes. I didn't check it.
- **Commands:** `git diff 76adf4c…HEAD`, and reads of the spec, `land-1.md`, `land-1.gate.md` and `decisions.md`. No tests run.
