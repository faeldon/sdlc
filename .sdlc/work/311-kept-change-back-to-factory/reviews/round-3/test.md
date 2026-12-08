VERDICT: PASS

## Notes

Both changes kept from round 2 were made.

- **Staged stray:** `_relanded_by_person()` now amends with `--only`. `test_a_relanded_close_never_commits_a_staged_stray` stages `stray.txt`, then asserts that close exits 1 and that neither `HEAD` nor `main` holds the file. The builder reports that it failed before the fix, with close exiting 0 and the file landing. I didn't reproduce that.
- **Guards:** `test_only_the_persons_train_records_a_relanded_landing_as_theirs` covers the `auto`, `autopilot` and `relanded` false cases. Removing either guard would change one of those messages and fail the test.
  - Its `person` + `relanded` case shows that the same setup does reach the rewrite, so the three unchanged cases aren't passing vacuously.
  - It also asserts that only `by=` changes, and that a second call changes nothing.

The three round-2 nits are still true:

- NIT: tests/test_land.py:5043: every kept line in the new tests comes from `behaviour`, so no test shows `kept_at_landing()` reading a change kept from another reviewer, or from two at once, with each `<role>:` prefix in the offer {tests S low}
- NIT: tests/test_land.py:5068: no case has `land-10` beside `land-9`, so sorting the round folders by name instead of number would still pass {tests S low}
- NIT: plugins/factory/scripts/landing.py:2199: if `_say_fixed` fails after `_amend_record` has succeeded, a rerun of `land-fix --commit` finds nothing changed and takes the already-made path, so the paragraph is never added; no test covers that failure {robustness S low}

The change folder has no `checks.md`.

**Gate:** `build/round-3.gate.md` records `GATE: PASS` for `./check.sh`, exit 0, tree unchanged. The part of the output it keeps doesn't show a test count.

**Run:** I ran `uv run --group dev pytest -q` on the two new tests, named, in the foreground: 2 passed.
