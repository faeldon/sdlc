# Notes

- [x] `tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the → dropped: duplicate of the adoption-test bug filed from the `tests/test_adoption.py:454` item
  person's global git config: with `commit.gpgsign=true` there, close's commit runs `gpg`, which
  the test's narrowed `PATH` (git, uv, python3 alone) can't find, and the test fails (round 1's
  gate). Isolate it from the global config (`GIT_CONFIG_GLOBAL` pointed at an empty file, or
  `commit.gpgsign=false` in the scratch repo). Not this change's code, so left out of it.

- [x] pre-existing: tests/test_adoption.py:454: `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config. With `commit.gpgsign=true`, close's commit can't find `gpg` on the test's narrowed `PATH` and fails, as in round 1's first gate attempt. Point `GIT_CONFIG_GLOBAL` at an empty file for the test, or set `commit.gpgsign=false` in the scratch repo. → bug: 2026-12-12-13
- [x] pre-existing: tests/test_adoption.py:423: `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config, so with `commit.gpgsign=true` close's commit can't find `gpg` on the test's narrowed PATH and the test fails. → dropped: duplicate of the adoption-test bug filed from the `tests/test_adoption.py:454` item
- [x] pre-existing: tests/test_adoption.py:454: `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config, so close's commit fails with `cannot run gpg` when `commit.gpgsign` is true (the gate record's attempt 1; the builder also put it in `notes.md`) → dropped: duplicate of the adoption-test bug filed from the other `tests/test_adoption.py:454` item
