VERDICT: PASS

## Notes

**Round 4's kept change is done.**
- **The fix:** in `land_parts()`, the shipped-but-uncommitted branch now also requires `_accept_state(where, folder, settled=True) == "PASS"`.
- **The test:** `test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed` follows the reported steps and asserts both that the checks are unpassed and that `auto` is refused with "acceptance checks to run: 1". From reading the code, it would fail without the new condition, and the builder reports it was red before the fix.
- **The passing path:** `test_an_auto_landing_with_passed_checks_commits_on_rerun` still covers a rerun that commits as `by=auto`.

**One limit of that branch, for information only (read from the code, not run, and not raised as a change).** If `checks.md` is edited after a refused commit and `accept` isn't run again, the latest attempt is still `PASS`. The edited check would then show as passed until the train runs it again as stacked. No test covers that case.

**Nits from round 4 that are still true:**
- NIT: tests/test_archive.py:2495: `HAND_GATE` has one attempt, so R3's "sum of `Waited:` over the attempts" would pass if only the last were read; add a second attempt that splits the 240 seconds {tests S low}
- NIT: tests/test_land.py:2065: the `failed` case of `test_a_failed_held_or_stale_precheck_lands_as_today` never asserts that `precheck` recorded `FAIL`, so it would still pass if `false` were held instead; assert the verdict for each case {tests S low}
- NIT: tests/test_skills.py:2370: nothing pins R9's Step 4 wording (checks passed, failed or held and why) in the build skill {tests S low}

**Checks:** the change folder has no `checks.md`, so there were none to judge.

**The run:**
- **Gate:** `build/round-5.gate.md` records `GATE: PASS` for `./check.sh`, exit 0, tree unchanged. The part of the record I read shows no test count, so I can't quote one.
- **My run:** `uv run --group dev pytest -q tests/test_land.py -k "refused_commit or commit_failed or auto_landing or precheck"` gave 15 passed, 149 deselected.
