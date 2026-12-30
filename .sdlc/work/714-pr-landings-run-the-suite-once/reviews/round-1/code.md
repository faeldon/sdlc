VERDICT: PASS

The change meets all eleven requirements, and the 50 tests in `tests/test_ci.py` and `tests/test_base_ci.py` pass. I didn't run the gate or any `checks.md` section.

## Notes
- **R1–R4 (config and workflow):** `scope` runs only on a push to the base branch, carries `continue-on-error`, and has job-level `pull-requests: read` and `checks: read`. `linux` and `windows` skip only on a push to the base with `scope`'s positive `true`, so no failure or skip in `scope` can skip a pull request's own checks.
- **R5–R8 (`tests/ci_skip.py`):** `decide()` is pure. `main()` fails towards running: any exception, a missing environment variable or a bad config writes `skip=false` and exits 0. The tests cover every condition left out one at a time, and the lookup failures through the real `gh_read` with `subprocess.run` patched.
- **R9–R11 (CI state, `[review] sensitive`, docs):** `skipped` reads as green, and the docs and config match the spec.
- NIT: tests/ci_skip.py:96: the check-runs read is one page (`per_page=100`). A head with over 100 runs, or with `linux` and `windows` pushed off the first page, reads as "check missing". That runs the suite, so it is never unsafe. {robustness S low}
- Done well: the skip is built to fail towards running the suite. The tests drive real `gh_read` failure shapes, not only a stand-in that raises. `test_decide_skips_only_a_tested_merge` is a table that drops one condition per row.
- I ran `tests/test_ci.py` and `tests/test_base_ci.py` with `-n 2`.
