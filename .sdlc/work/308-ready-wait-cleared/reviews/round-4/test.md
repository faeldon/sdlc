VERDICT: PASS

## Notes

Both changes kept from round 3 were made.

- **Rerun of a failed `auto` commit:** `land_parts()` now counts a shipped but uncommitted change's checks as passed (`_shipped_uncommitted()`). `test_an_auto_landing_with_passed_checks_commits_on_rerun` covers the case asked for: passed checks, a commit hook that refuses, then a rerun that commits once with `Sdlc-Landed: by=auto`. The builder reports it failed before the fix with the signal refusal; I didn't re-run it that way.
- **README signal list:** it now says "acceptance checks not already passed on the build as it stands".

The rework's new `vouched` condition has its own test, `test_an_unvouched_pass_is_not_passed`. The `stage == "shipped"` half of `_shipped_uncommitted()` is guarded by the stale and edited cases of `test_a_failed_held_or_stale_precheck_lands_as_today`; I judged this by reading the code, not by mutating it.

All three nits from round 3 are still true:

- NIT: tests/test_archive.py:2495: `HAND_GATE` has one attempt, so R3's "sum of `Waited:` over the attempts" would pass if only the last were read; add a second attempt that splits the 240 seconds {tests S low}
- NIT: tests/test_land.py:2065: the `failed` case of `test_a_failed_held_or_stale_precheck_lands_as_today` never asserts that `precheck` recorded `FAIL`, so it would still pass if `false` were held instead; assert the verdict for each case {tests S low}
- NIT: tests/test_skills.py:2370: nothing pins R9's Step 4 wording (checks passed, failed or held and why) in the build skill {tests S low}

**Checks:** the change has no `checks.md`, so there was nothing to judge.

**Gate:** `build/round-4.gate.md` records `Verdict: PASS` for `./check.sh`, exit 0. The record keeps only the last 80 lines of output, which don't include the pytest count.

**What I ran:** `uv run --group dev pytest -q -p no:cacheprovider` on three tests in `tests/test_land.py`, with 4 passed (one test has two cases):
- `test_an_auto_landing_with_passed_checks_commits_on_rerun`
- `test_an_unvouched_pass_is_not_passed`
- `test_checks_passed_on_the_build_as_it_stands_are_no_signal`
