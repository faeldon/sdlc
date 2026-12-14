- KEPT: code: C1: `.sdlc/round-tests.py:828`: when the caller's name matches the callee's parameter (`_f(d / "ship")` into `def _f(d)`), the listing isn't read, so R7 doesn't hold for that shape.
- KEPT: code: C2: `.sdlc/round-tests.py:1357`: matching shared names by path drops tests that read `templates/spec.md` or `templates/plan.md` only through the helper `_upgraded()`, so a round can miss a failure the landing then catches.
- KEPT: test: C3: `tests/test_round_tests.py`: no test would fail without R4's branch for a string ending in `<parent>/<name>`, because the only full-path reader is already picked by the path needle.
- KEPT: test: C4: `tests/test_round_tests.py`: the R5 test doesn't show that `select()` uses `helper_listers()`, because the folder needle `"ship"` picks the test anyway.
- KEPT: test: C5: `tests/test_round_tests.py`: nothing tests that `reads_source()` reads the `--script` overflow marker as naming its paths (R8).
- KEPT: test: C6: `tests/test_round_tests.py`: the `_folders()` half of the overflow test passes without the `**` marker.
- KEPT: test: C7: `tests/test_round_tests.py`: two R9 rules are untested, dropping a case whose definitions are all gone and reading `land-*.gate.md` records.
- KEPT: test: C8: `.sdlc/work/373-round-gate-narrows/checks.md`: the `shares` token already matches HEAD's docstring, so removing R14's shared-file-name sentence would leave the check green.

## Notes

**What I ran.** A read-only Python script (`uv run … python -B`) loaded both the working selector and HEAD's, and `git status` afterwards showed only the change's own files.
- **C1:** `lists()` gave False for `d / "ship"`, `d=d / "ship"` and the passed-on parameter, and True with the local named `base`. HEAD's selector gave False for all four, so this is an R7 gap rather than a regression.
- **C2:** for `templates/spec.md`, HEAD picks `test_factory_depth.py`, `test_factory_loop.py` and `test_factory_decisions.py`, and the new selector picks none of them. For `plan.md`, only `depth` and `decisions` are lost, because HEAD didn't pick `loop` either.
- **C6:** with `**` removed from the result, the skill file is still listed.
- **C8:** I counted each token in the old and new docstrings. Only `shares` is in HEAD's, and `tracked path shares` is only in the new one.

I settled C3, C4, C5 and C7 by reading the tests and the code; I ran no test or check.

**C2 and the spec.** R4's wording covers only "that test's code", so the current behaviour follows it literally. I kept the change because these tests really do read the file. The fix only widens the pick: carry a helper's shared-name read to the tests that call it, as `helper_listers()` does for listings. If `FACTORY_README_CAP` or R3's caps would then have to rise, the spec says to ask first.

**C8 and the untouched list.** The script lists it as untouched, but `checks.md` is new in this change, so the problem isn't pre-existing.
