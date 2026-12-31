VERDICT: PASS

## Notes
- **checks.md** has one check, "The tracker's issue() names all four of the register's reads". It has three commands. I read it and, as the instructions say, didn't run it. I ran the same three greps by hand against the code as it stands, to see what it would do. The `four ways` match and the `listing's place (fresh(), 783)` match both succeed. The `reads it three ways` count is 0, so the `grep -qx 0` accepts it. I expect the check to pass.
- I didn't build a separate uninstall fixture beyond the test. The change's own test covers the `CLAUDE.md`-imports-`docs/GUIDE.md` case.
- I didn't run the whole suite. The gate record `build/round-1.gate.md` shows `Verdict: PASS` (`Scope: round`, exit 0).

## Evidence
- **Gate record.** I read `build/round-1.gate.md`. It is green: `./check.sh --round --remote`, exit 0, tree unchanged.
- **Lock.** In `scripts/register_github.py` I confirmed a `_copy_lock()` context manager on its own `REGISTER_LOCK` file, built on `sdlc.closing._lock`. It is separate from `_main_lock()`. It is taken around the load, change and save in `_touched()` and at the two save points in `fresh()` (lines 244 and 264). An `OSError` is suppressed, so a copy or lock that can't be written leaves the register write and the reading as they were. The module docstring describes it as never held around a GitHub call.
- **Tests.** I ran `tests/test_register_github.py` and `tests/test_setup_lifecycle.py` with the filter `copy or lock or uninstall or guide or digit or superscript or wrote or sends`. 47 passed. I also ran the import-related uninstall test. It passed.
- **Uninstall.** `guide_passage()` follows a guide's imports one level deep and returns `present`, the first file holding the passage. The change adds that `present` to the files uninstall reads for `mentions`.
- **Docstring.** `issue()` in `scripts/trackers/github.py` now says "reads it four ways" and names `fresh()`'s listing-place read (783).
- **Not run.** I didn't run an end-to-end `sdlc.py uninstall` command in a scratch repo. My attempted fixture only created a `CLAUDE.md`. The uninstall evidence is therefore the passing test and the code reading above.
