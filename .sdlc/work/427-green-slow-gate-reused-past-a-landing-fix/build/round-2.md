I've addressed all eight kept changes and the nit. Every change this round is a new test; the code in `landing.py` is unchanged. All 13 tests for this change pass, and the changed files are lint- and format-clean. I didn't rerun the full suite; the gate runs it next.

To make sure the new tests aren't trivially green, I removed each rule from the code one at a time. Each removal failed exactly the test case for that rule, and I put the file back after each one.

**The kept changes**
- **code: order and identity in `_stack_matches()`:** added `test_a_stack_matches_only_the_same_changes_in_the_same_order`. It builds a real two-commit stack and checks that the match is refused when the changes are reordered, when another change sits below the tip, when one is left out, or when the base is different. Removing the identity check fails it.
- **code: an unvouched earlier record:** covered by the `unvouched` case of `test_an_earlier_build_the_reuse_cant_take_runs_it_in_full`. It edits `build/land-1.build.md` without vouching for it before the rerun, and the build then runs in full. Removing the `vouched` check fails it.
- **code: `build_when` unset or not a valid regex:** the test harness now takes `build_when` as a parameter. `test_no_reuse_without_a_valid_build_when` covers both, unset and `"("`, with a docs-only fix, and the build runs in full. Hard-coding `build_when` fails both. With `build_when` unset every change already calls for the build, so the test needs no sensitive path for that.
- **test: an unvouched earlier record:** the same `unvouched` case as above.
- **test: a reordered batch:** the same `_stack_matches()` unit test as the first item.
- **test: `build_when` unset or not a valid regex:** the same two cases as above.
- **test: a non-PASS attempt as the candidate:** added the `failed` case. The earlier attempt is a vouched FAIL, and the build runs in full. Removing the PASS check fails it.
- **test: the loop's output:** added `test_train_run_says_a_build_was_reused`. It feeds `_run_loop()` a stand-in reading that has a reuse, and checks for `train: build reused from land-1 on 002-bb` on stderr. Removing the line fails it.

**The nit:** added two more cases to the same test. In `other-command` the earlier attempt names a different `Command:`, and in `itself-reused` it carries a `Reused:` line. In both the build runs in full, and removing the matching check fails that case.

`plan.md` now lists the new tests. I dropped the note about the loop's line having no test, since it has one now. One note remains in `notes.md`: a reused attempt has no `Seconds:` line, so anything that later counts build attempts should skip `Reused:` ones.

No new decisions. D1 from round 1 (looking for the earlier green build in earlier landing rounds' records, not only the running train) still stands, and the new tests use that design.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_train.py -k "docs_only_fix_reuses or green_build_cant_cover or no_reuse_without or reuse_cant_take or stack_matches_only or says_a_build_was_reused"
$ uv run --group dev ruff check tests/test_train.py plugins/factory/scripts/landing.py && uv run --group dev ruff format --check tests/test_train.py plugins/factory/scripts/landing.py
```

I fixed the red gate: four existing tests in `tests/test_train.py` were failing because a helper I added in round 2 had the same name as an older one. I didn't rerun the whole suite; the gate runs it next.

**Cause:** I named my new helper `_failed(tree)`, and the file already had `_failed(root, name)` at line 1485. Mine came later in the module and replaced it, so four tests that call the old one hit a `TypeError` (two arguments given where one was expected):
- `test_a_sed_backup_is_named_and_a_resolution_that_then_finishes_goes_on`
- `test_a_rerun_commit_that_lands_clears_the_trains_refusal`
- `test_a_refused_commit_whose_stray_is_removed_commits`
- `test_a_refusal_with_nothing_changed_stays_an_eject_naming_it`

Lint didn't flag the duplicate name.

**Fix:** I renamed mine to `_build_failed` and changed its one use, in `test_an_earlier_build_the_reuse_cant_take_runs_it_in_full`. Nothing else changed: `landing.py`, the docs, `plan.md` and `notes.md` are as they were.

**Tests run by name:** the four that failed plus all 13 of this change's tests, 17 passed. Lint and format checks on the test file are clean.

No new decisions. D1 from round 1 still stands.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_train.py -k "sed_backup_is_named or rerun_commit_that_lands_clears or refused_commit_whose_stray or refusal_with_nothing_changed or docs_only_fix_reuses or green_build_cant_cover or no_reuse_without or reuse_cant_take or stack_matches_only or says_a_build_was_reused"
$ uv run --group dev ruff check tests/test_train.py && uv run --group dev ruff format --check tests/test_train.py
```
