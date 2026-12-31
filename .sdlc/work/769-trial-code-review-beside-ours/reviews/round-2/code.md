VERDICT: PASS

The cost finding from round 1 is fixed. `records()` now calls `_ever_recorded()`, which runs one `git log --full-history --diff-filter=A --name-only` over `<work>/*/runs/trial.md`. It reads only the landed and dropped changes that name returns. A dropped change is still found, because `--full-history` follows the `Drop` merge's second parent. `test_the_count_shows_only_the_changes_that_ever_held_a_record` and the dropped-change test both cover this. `tests/test_trial.py` passes, 23 tests.

## Notes
- NIT: plugins/factory/scripts/trial.py:97: the comment above `TRIAL_CHANGES` and the constants after it only restates what the names say. Remove it. {style S low}
- NIT: plugins/factory/scripts/trial.py:1006: `share = c["rework"] / c["kept"]` divides by every `KEPT` line of the round, other reviewers' included, so a reviewer's `rework_usd` is diluted by the docs and tests reviewers' kept changes. This is probably what R16 means by "split by kept finding", but the report doesn't say so. Say it there, or count `code` kept only. {robustness S low}
- Done well: `_ever_recorded` is one `git log` with a docstring that says why it exists. The `show` closures bind `commit` and `name` as defaults, so the loop doesn't capture late.
- Ran `tests/test_trial.py` only. I didn't run the gate.
