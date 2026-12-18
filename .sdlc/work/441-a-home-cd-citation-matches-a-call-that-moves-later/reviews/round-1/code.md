VERDICT: PASS

I found no Critical or Required findings. The change meets the intent and R1 through R3. I read the diff and the tests, and the gate record shows PASS on attempt 2. I ran no tests myself.

## Notes
- **Mechanism:** `_home_walk()` now returns both the calls that started at home and the subset whose every move is home. `_home_calls()` keeps its old meaning, so the 305, 322 and 337 tests are untouched.
- **Whole match only:** `_home_run()` adds a started-at-home call only when `rest` matches it whole (`_expected_run([call], …)` finds a call). A part match still goes through the old home-only set, which is what the intent asks for.
- **Same position tracking:** `at_home` tracking is unchanged, so a call made after a move with no reset line is still refused.
- **Tests:** two new tests use 436's real shape, one for the whole match and one for the cases that stay refused.
  - They cover the builder and behaviour roles, a worktree, and a `!`-led red and green run.
  - They cover a part-only citation, a call made after a move away, and the call after a call that moved.
  - The evidence record's other readers are not touched.
- **Gate:** attempt 1 failed on one unrelated test, `test_rework_hands_the_builder_its_cheap_nits`. The worktree path ends in `-moves-later`, so `"later" not in prompt` matched the path and not a nit. The builder narrowed that assertion to the nit's own text. This is sound and keeps the test's meaning.
- **Docs and module list:** the module docstring and the `_home_calls()` docstring are updated with the 441 reason. `test_modules.py`'s `EVIDENCE_NAMES` gains the two new names.

- NIT: plugins/factory/scripts/evidence.py:596: `_home_run()` runs `_expected_run([call], …)` once per started call, on top of the final lookup. This is only extra work on a long record, and it is bounded by the number of calls. {robustness S low}
