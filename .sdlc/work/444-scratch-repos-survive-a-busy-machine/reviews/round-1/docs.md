VERDICT: PASS

The diff changes tests only: `tests/test_git_harness.py` and a new `tests/test_session_temp.py`. No command, flag, key, path or default in any doc I read is now false. The tests cover a trace of git's own housekeeping and pytest's session cleanup. Nothing here is a convention or invariant a reader of the docs needs and couldn't find elsewhere.

## Notes
- NIT: tests/test_session_temp.py:1: The docstring says "ruled out here", which is true of the pytest suspect but doesn't state the cause that was found. The cause is stated in `test_git_harness.py`, so a pointer would help whoever reads the first file. {docs S low}
- Done well: both test docstrings name the cause and the evidence behind it. This leaves the repo's docs as they were.
- Read: `AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md` for mentions of `basetemp`, `pytest-of` and `tmp_path` (none). `docs/REFERENCE.md:1136` mentions `pytest-of-<user>`, but only as an example of a path in prose, so it is unaffected. Also read `intent.md`, `git status` and `git diff`. I ran no commands that check a doc's claims, since the diff makes none.
