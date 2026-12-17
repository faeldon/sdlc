VERDICT: PASS

The spec names no end-to-end command beyond the train harness, so I ran the closest path, which is the change's own train tests. The 13 tests cover each case in the Outcome: a docs-only fix reuses the green build, and the build runs in full for a `build_when` path, a sensitive path, a moved base, a changed batch, an unset or invalid `build_when`, or no earlier green build. They also cover the train's "build reused" line. All passed.

## Notes
- `checks.md`: this change has none, so there is nothing to read or run.
- The gate record for round 2 (`build/round-2.gate.md`) heads `GATE: PASS`, so I did not run the gate again. Its first attempt failed on a `_failed()` TypeError in `tests/test_train.py`. The record's final result is PASS.
- I did not check the README and REFERENCE.md text against the code beyond reading the diff. It matches the spec's reuse conditions.

## Evidence
```
$ uv run --group dev pytest tests/test_train.py -q -n "${SDLC_CPUS:-2}" -k "reuses_the_green_build or cant_cover or valid_build_when or reuse_cant_take or stack_matches or says_a_build_was_reused"
```
