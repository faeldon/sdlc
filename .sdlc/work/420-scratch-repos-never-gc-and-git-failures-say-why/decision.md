DECISION: READY

**Why**: The build meets all three Outcome items. `git_identity()` now sets `gc.auto = 0` and `maintenance.auto = false`, and a test reads both back through a child `git config`. One `pytest_runtest_makereport` hook adds git's stderr (or stdout) to a failing `CalledProcessError` report. Only `tests/conftest.py` and the new `tests/test_git_harness.py` changed. All three reviewers returned PASS and `./check.sh` is green. `notes.md` and `decisions.md` don't exist, so no undone items or defaults are open.

**Open items**
- None open. The one NIT, from reviewer-code, is that the section title in `tests/conftest.py:136` embeds the whole command line. It is style-only and low value.

**Decisions to confirm**
- None. There is no `decisions.md`.

**For the person at ship**
- Look first at the `pytest_runtest_makereport` wrapper in `tests/conftest.py`. Check that it only appends to `report.sections` and never changes an outcome. Then look at `tests/test_git_harness.py`.
- No published interface is touched.
- Nobody can confirm from the reviews that the intermittent exit-128 flake is gone, because it was intermittent. If it recurs, the report will now show git's message.

- IMPACT: none — test-suite change only; nothing a release holder receives changes.
