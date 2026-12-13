Tests no longer read your global or system git config, so a global `commit.gpgsign=true` can't fail the suite any more. A full run of the gate (`factory.py check 353`) passed with the new setting in force for every test. That run finished in the background after my 10-minute timeout ran out, so the evidence below cites only the named tests I ran in the foreground.

**What changed** (only `tests/`; nothing in `scripts/` or `plugins/`):
- **`tests/conftest.py`:** a new session fixture writes one empty file to stand in as git's global config. The autouse `git_identity` fixture now sets `GIT_CONFIG_GLOBAL` to that file and `GIT_CONFIG_NOSYSTEM=1` for every test, on top of the author identity it already set. Git and the scripts that tests start inherit both.
- **`tests/test_adoption.py`:** I removed the one-test override added in `207a4a8a`, since the shared fixture now does the same thing. The test also lost its `monkeypatch` parameter, which it no longer uses and which the suite-shape check would flag. Its docstring now points to `conftest.py`.
- **`tests/test_suite_shape.py`:** new test `test_no_test_reads_the_persons_global_or_system_git_config`, marked `portable`.
  - It writes `commit.gpgsign=true` and `gpg.program=/nonexistent/gpg` into a fake home's `.gitconfig`, its `~/.config/git/config` and a fake system config. Your real `~/.gitconfig` is never touched.
  - It shows a commit in a scratch repo succeeds while the fixture is in force.
  - It then removes `GIT_CONFIG_GLOBAL`, and separately `GIT_CONFIG_NOSYSTEM`, and checks the commit fails each time. That proves the fake config really triggers signing, so the test can't pass by accident.
  - Before the fixture change it failed as expected: exit 128, "cannot exec '/nonexistent/gpg'… gpg failed to sign the data".

**The intent's open question:** no test depended on a global git setting. Every test now runs with an empty global config, and the whole suite passed. No test reads your real config, so none needed to opt out.

**`plan.md`:** none. This is Tier 1 and touches only three test files.

**`notes.md`:** nothing added.

**Windows:** the new test is `portable` because the fixture also covers the Windows CI job. I couldn't run it on Windows here. It assumes Git for Windows reads `HOME` for its global config, which is its documented behaviour.

- DECISION: [default] Put the new test in `tests/test_suite_shape.py` rather than a new file. Going ahead with that unless told otherwise.
  - OPTION: `tests/test_suite_shape.py` — it already holds tests about the suite itself; one more test makes the file a bit longer
  - OPTION: a new `tests/test_git_isolation.py` — easier to find by name; adds one more small file
  - WHY: that file's docstring says it holds checks on the suite itself, which this test is

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_suite_shape.py tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist
$ uv run --group dev ruff check tests/conftest.py tests/test_suite_shape.py tests/test_adoption.py && uv run --group dev ruff format --check tests/conftest.py tests/test_suite_shape.py tests/test_adoption.py
$ uv run --group dev pytest -q tests/test_train.py::test_the_lock_is_reentrant_in_a_thread_and_exclusive_across_threads
