VERDICT: CHANGES

- CHANGE: tests/test_train.py: nothing tests that an unvouched earlier build record is refused. Delete `or not factory.vouched(tree, folder, path)` from `_reusable_build()` and all five new tests still pass. Add a case where the earlier `build/land-1.build.md` is edited or forged after the script wrote it, then rerun with the docs-only fix, and assert the train names `build` and writes no `Reused:` attempt.
- CHANGE: tests/test_train.py: the outcome's "reordered" full run has no test. The `changed-batch` case adds a change, so the commit count alone rejects it, and deleting the `all(has(...) and not has(...))` folder check from `_stack_matches()` leaves every test green. Add a test with the same base and the same number of commits, but the changes in another order (two changes swapped), and assert there is no reuse. Calling `_stack_matches()` on a real two-commit stack with `live` in both orders is enough.
- CHANGE: tests/test_train.py: the outcome's "`build_when` is unset or not a valid regex" full run has no test in either shape. Add both (unset with a sensitive path that makes the build due, and an invalid regex such as `"("`) after a green land-1 build and a docs-only fix, and assert `build` is named and nothing is reused.
- CHANGE: tests/test_train.py: only a PASS may be reused, but no test has a non-PASS attempt as the candidate. Delete `attempt["verdict"] != "PASS" or` and the suite stays green, which would let a red slow gate be reused as green. Add a case where the earlier train's only build attempt on a matching stack is a vouched FAIL, rerun with a docs-only fix, and assert the build runs.
- CHANGE: tests/test_train.py: "the loop's output says so" has no test. Deleting the `train: build reused from …` print in `_run_steps()` fails nothing, because `drive_train` never goes through the loop and the docs-only test asserts only the reading's `reused` key. Add a test that runs `_run_steps()` (or `train --run`) over a reading with `reused` and asserts that line on stderr.

## Notes

- The gate's record is green: `./check.sh`, attempt 1, exit 0, 476.9s, build `c02abe614c4d5150`. Its 80-line tail doesn't include the pytest count.
- I ran `uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_train.py::test_a_docs_only_fix_reuses_the_green_build tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full`: 5 passed in 27.37s.
- Well covered: the end-to-end reuse with its vouched record and reading, and full runs for a `build_when` path, a sensitive path, a moved base and an added change. All run through the real train harness.
- There is no `checks.md`, and none of the new tests is a revert-only acceptance check.
- NIT: tests/test_train.py:4269: the reuse skips an attempt whose `Command:` differs from the base's `[commands] build`, and skips a `Reused:` attempt as a source; neither rule has a case {tests S med}
- NIT: tests/test_train.py:4248: the reuse test could assert the tip's `check` gate step still ran, since the intent says `check` always runs {tests S low}
- NIT: tests/test_train.py:4233: `aa` is created and then only `del`eted; drop the binding and the `del` {style S low}
