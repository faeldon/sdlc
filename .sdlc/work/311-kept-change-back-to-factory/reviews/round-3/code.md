VERDICT: PASS

## Notes

Both changes kept last round are made.

- **The amend:** `_relanded_by_person()` now amends with `--only`, so it rewrites the message and leaves anything staged out of the commit. `test_a_relanded_close_never_commits_a_staged_stray` stages a file outside the change's folder. It checks that close refuses and that neither `HEAD` nor `main` holds the file.
- **The guards:** `test_only_the_persons_train_records_a_relanded_landing_as_theirs` covers all three cases that must leave the message unchanged. On the `by=autopilot impact=…` line it checks that only `by=` becomes `person`, and that a second call changes nothing. The positive case shows the unchanged cases don't pass just because the train goes unread.

The two nits from round 2 are still true:

- NIT: [correctness] plugins/factory/scripts/landing.py:2199: if `_say_fixed()` fails, or the process dies after `_amend_record()`, a rerun of `land-fix --commit` finds nothing changed and never reaches `_say_fixed()`. It then refuses as "the builder changed nothing", so the paragraph can't be added on a retry {robustness S low}
- NIT: [correctness] tests/test_land.py:5262: R6's "second conflict" case greps one source line of `cmd_resolve()` rather than driving the stop, so rewrapping that string breaks the test, and an unreachable message would still pass it {tests M low}

**Done well:** the comment on the amend says why `--only` is there: a stray is left for `_amend_record()` to refuse. That should keep someone from removing the flag later.

**Run:**
- `uv run --group dev pytest -q tests/test_train.py -k "records_a_relanded or staged_stray or lands_through_a_fix"`: 3 passed.
- I read the round 3 gate record (`./check.sh`, PASS) and did not rerun the gate.
