VERDICT: PASS

## Notes

- **End-to-end path:** The intent names no command, so I ran the closest path, the change's own tests in `tests/test_train.py`. All 13 passed, in one worker.
- **Reuse:** A real train on a scratch repo passes its slow gate, has a landing review keep a fix, and reruns with a docs-only fix. It names no `build` step and lands with a vouched `Reused: land-1 attempt 1` record that says `build: reused from land-1`.
- **Full runs:** The build still runs for a fix on a `build_when` path, a fix on a sensitive path, a moved base and an added change. It also runs when `build_when` is unset or `"("`, and when the earlier record is unvouched, a FAIL, by another command or itself a reuse.
- **Order and output:** `_stack_matches()` refuses a reordered stack on a real two-commit repo. The loop prints `train: build reused from land-1 on 002-bb` (that test uses a stand-in reading).
- **Kept changes from round 1:** The rework covers each with a test case that passed here. I didn't repeat the builder's remove-the-rule runs.
- **`checks.md`:** The change has none (Tier 1), so there was nothing to read.
- **Suite:** I didn't rerun it. The round's gate record, `build/round-2.gate.md`, is PASS on its second attempt. Its first attempt failed on a helper name clash in the new tests, which was fixed before the passing run.

## Evidence

```
$ uv run --group dev pytest -v -p no:cacheprovider -n 1 tests/test_train.py -k "docs_only_fix_reuses or green_build_cant_cover or no_reuse_without or reuse_cant_take or stack_matches_only or says_a_build_was_reused"
```
