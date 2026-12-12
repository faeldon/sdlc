# 343-idle-and-rest-causes — entries

## [2026-12-12-13] [bug] The no-tracker adoption test reads the person's global git config and fails when commit signing is on

Found by the review of 343-idle-and-rest-causes.
pre-existing: tests/test_adoption.py:454: `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config. With `commit.gpgsign=true`, close's commit can't find `gpg` on the test's narrowed `PATH` and fails, as in round 1's first gate attempt. Point `GIT_CONFIG_GLOBAL` at an empty file for the test, or set `commit.gpgsign=false` in the scratch repo.

Severity: med
Paths: tests/test_adoption.py
