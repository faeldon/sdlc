VERDICT: PASS

## Notes

- NIT: plugins/factory/skills/build/SKILL.md:719: the new `precheck` paragraph has a line well past the wrap width of its neighbours {style S low}
- NIT: [correctness] plugins/factory/scripts/landing.py:558: for a change shipped but not committed, `passed` ignores the record's verdict, so a vouched `FAIL` or held attempt also shows as "passed on the build as it stands". `cmd_land()` never ships such a change, so only an uncommitted ship by hand reaches this. Requiring `_accept_state(where, folder, settled=True) == "PASS"` in that branch would close it {robustness S low}

**Last round's changes, all made:**
- **Rerun of a failed `auto` commit:** `land_parts()` now counts a shipped but uncommitted change's checks as passed. The new test has a commit hook refuse the first `land --by auto`, and the rerun commits once with `Sdlc-Landed: by=auto`.
- **README signal list:** it now says "acceptance checks not already passed on the build as it stands".
- **Unvouched `PASS` (nit):** a check is marked `passed` only when the record is vouched, and a new test covers a hand-edited record.

**Done well:** both new tests exercise the real path (a real `precheck`, a real commit hook, a real edit to the record). The build report says both failed before the fix.

**Gate:** `build/round-4.gate.md` records `./check.sh` as PASS, exit 0. I didn't rerun it, and I saw no test count in the parts I read.

**Tests I ran** (foreground, 2 passed):
- `tests/test_land.py::test_an_auto_landing_with_passed_checks_commits_on_rerun`
- `tests/test_land.py::test_an_unvouched_pass_is_not_passed`
