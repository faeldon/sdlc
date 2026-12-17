VERDICT: PASS

## Notes

The rework made every change kept last round, all in `tests/test_train.py`:
- **Order and identity in `_stack_matches()`:** a unit test on a real two-commit stack covers a reordered batch, a different change below the tip, a change left out and a different base.
- **Unvouched earlier record:** the `unvouched` case edits `build/land-1.build.md` without vouching for it and asserts that the build runs in full.
- **`build_when` unset or not a valid regex:** `test_no_reuse_without_a_valid_build_when` puts both through a docs-only fix.
- **Non-PASS candidate:** the `failed` case makes the earlier attempt a vouched FAIL.
- **The loop's output:** `test_train_run_says_a_build_was_reused` asserts the stderr line through `_run_loop()`.

Both round 1 nits are still true, so they are raised again word for word:

- NIT: plugins/factory/scripts/landing.py:3833: a newer vouched FAIL on a stack that matches is skipped, so an older PASS can be reused over a more recent red build of content `build_when` can't tell apart (for example, a red run from before this change shipped); stop looking once a newer matching attempt is red {robustness S low}
- NIT: tests/test_train.py:4230: `aa` is bound only to be `del`eted; call `_ready(...)` without assigning it {style S low}

Done well: the refusal cases share one harness with a `before(tree)` hook, and each case changes one field of a real record the script wrote, so each tests a single guard. The `other-command` and `itself-reused` cases also cover two guards nobody had asked for by name.

What I ran:
- The gate record `build/round-2.gate.md`: PASS on attempt 2 with `./check.sh`. Attempt 1's red was a helper name collision, fixed by the rename to `_build_failed`.
- `uv run --group dev pytest -q -n 1 tests/test_train.py -k "docs_only_fix_reuses or green_build_cant_cover or no_reuse_without or reuse_cant_take or stack_matches_only or says_a_build_was_reused"`: 13 passed.
