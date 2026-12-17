VERDICT: PASS

## Notes
This is a Tier 1 change, so the intent's Outcome is the spec. The paths I ran are the ones its own tests exercise:
- **Staleness filter:** a path the base ignores is not counted as unreviewed. `test_a_path_the_base_ignores_is_never_unreviewed` covers it.
- **Retried `land-fix --commit`:** the paragraph is added once. `test_a_retried_fix_commit_says_the_fix_once` covers it.
- **Far-behind change:** it is brought up to date before the first stack. The far-behind tests cover it.

All 6 selected tests pass after the rebase. I did not rerun the gate. Its record is `build/round-1.gate.md`.

`checks.md` has one check, "The resolver keeps a deletion". It looks for the sentence `A side that deletes lines is a deletion to keep, never "keep both".` in `resolver.md`. I expect it to exit 0. I confirmed the sentence is there by running the same `tr | grep` part of it, not the check itself.

## Evidence
```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py -k "far_behind or base_ignores or retried_fix or brought_up"
$ tr -s '[:space:]' ' ' < plugins/factory/agents/resolver.md | grep -c 'A side that deletes lines is a deletion to keep, never "keep both".'
```
