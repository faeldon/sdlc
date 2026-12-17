VERDICT: PASS

`gc.auto = 0` and `maintenance.auto = false` are in the session's git config, and a failing `CalledProcessError` now carries git's own output in its report. No finding blocks it.

The intent has no `spec.md` or `plan.md`, as expected for Tier 1, so I checked the diff against the Outcome list.
- **Outcome 1, git config:** `git_identity()` writes both settings into the one config file every test and child reads. `test_no_scratch_repo_runs_git_automatic_gc_or_maintenance` runs a child `git config --get` for each in a fresh repo.
- **Outcome 2, stderr in the report:** `pytest_runtest_makereport` is a wrapper hook. It adds a section with the command's stderr, or its stdout when stderr is empty, and it decodes bytes. It only appends to `report.sections`, so the test's outcome stays as pytest set it. This one hook covers all the `_git` helpers.
- **Outcome 3, no production code change:** The diff touches only `tests/conftest.py` and the new `tests/test_git_harness.py`. The gate record (`build/round-1.gate.md`) is `GATE: PASS`.

## Notes
- **Done well:** the hook tests drive the wrapper by hand with a real `CallInfo`. They cover the git case, the stdout fallback with bytes, and the no-section cases (a pass, another exception, an empty capture). The no-section cases also check that the hook never changes the outcome.
- **Not run:** I ran no tests of my own. I read the gate record, which says the full `./check.sh` passed.
- NIT: tests/conftest.py:136: the section title embeds the whole command line, which can be very long for a big `git` argv {style S low}
