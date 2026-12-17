VERDICT: PASS

## Notes

The rework made all eight kept changes and the nit handed to the builder:

| Kept change | Test that now covers it |
|---|---|
| Reordered batch, or another change below the tip (code and test) | `test_a_stack_matches_only_the_same_changes_in_the_same_order`, on a real two-commit stack |
| Unvouched earlier record (code and test) | the `unvouched` case of `test_an_earlier_build_the_reuse_cant_take_runs_it_in_full` |
| `build_when` unset or not a valid regex (code and test) | `test_no_reuse_without_a_valid_build_when[when-unset, bad-regex]` |
| A non-PASS attempt as the candidate | the `failed` case, which is a vouched FAIL |
| The loop says a build was reused | `test_train_run_says_a_build_was_reused`, which asserts the stderr line through `_run_loop()` |
| Nit: a different `Command:`, or a `Reused:` attempt as the source | the `other-command` and `itself-reused` cases |

- **Gate:** `build/round-2.gate.md` reads `GATE: PASS`. Attempt 1 failed with `4 failed, 6512 passed, 76 skipped in 429.07s (0:07:09)` because of a helper name collision, and attempt 2 is `Verdict: PASS` on `./check.sh`.
- **Named run:** `uv run --group dev pytest -q -n 1 -rs tests/test_train.py -k "docs_only_fix_reuses or green_build_cant_cover or no_reuse_without or reuse_cant_take or stack_matches_only or says_a_build_was_reused"` gave 13 passed, none skipped.
- **Checks:** the change has no `checks.md`.

The two round-1 nits are still true:

- NIT: tests/test_train.py:4248: the reuse test could assert the tip's `check` gate step still ran, since the intent says `check` always runs {tests S low}
- NIT: tests/test_train.py:4233: `aa` is created and then only `del`eted; drop the binding and the `del` {style S low}
