VERDICT: PASS

## Notes

**The change kept last round is done.**
- **The fix:** `accept_build()` now keeps the uncommitted digest while a change is stamped `shipped` and its commit has failed. The separate `settled=True` branch in `land_parts()` is gone, so an old `PASS` has to match the current build and `checks.md`.
- **The test:** `test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed` follows the reported steps with no `accept` run. It asserts that the checks are unpassed, the batch isn't `clear`, `auto` is refused and no `Sdlc-Landed` commit exists. The old branch would have read the earlier `PASS`, so the test fails without the fix. The builder reports it was red before the fix.
- **Neighbouring cases:** an unedited rerun still commits as `by=auto`, and a `FAIL` after a refused commit still shows unpassed. `test_a_pass_recorded_at_build_is_current_at_test` now also covers the digest at `shipped` before and after the commit.

**Nits from round 5 that are still true:**
- NIT: tests/test_archive.py:2495: `HAND_GATE` has one attempt, so R3's "sum of `Waited:` over the attempts" would pass if only the last were read; add a second attempt that splits the 240 seconds {tests S low}
- NIT: tests/test_land.py:2065: the `failed` case of `test_a_failed_held_or_stale_precheck_lands_as_today` never asserts that `precheck` recorded `FAIL`, so it would still pass if `false` were held instead; assert the verdict for each case {tests S low}
- NIT: tests/test_skills.py:2370: nothing pins R9's Step 4 wording (checks passed, failed or held and why) in the build skill {tests S low}

**Checks:** the change folder has no `checks.md`, so there were none to judge.

**The run:**
- **Gate:** `build/round-6.gate.md` records `GATE: PASS` for `./check.sh`, exit 0, tree unchanged. The part of the record I read shows no test count.
- **My run:** I ran these five tests in `tests/test_land.py` by name with `uv run --group dev pytest -q`, and got 8 passed (the last one is parametrized):
  - `test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed`
  - `test_an_auto_landing_with_passed_checks_commits_on_rerun`
  - `test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed`
  - `test_a_pass_recorded_at_build_is_current_at_test`
  - `test_a_failed_held_or_stale_precheck_lands_as_today`
