VERDICT: PASS

The change adds tests and notes only. It makes no code change, which is right: the suspect named in the intent isn't the cause.

## Notes
- The cause in `notes.md` is a different one, and it is backed by evidence. It was git's detached `maintenance run --auto`, whose `repack -d` deletes loose objects and their folders. That repack is what produced "unable to create temporary file". 420's config already switches it off. The notes tie all four reds to trees built before 420, and they name the failing step (`commit` / `add -A` in the change-5 step). The intent's "even after 420" rests on one red, 421's, which ran on a pre-420 tree.
- The Outcome asks for a test that "fails before the fix and passes after it". The fix landed in 420, so I accept the new tests as regression pins, with these gaps:
  - `tests/test_git_harness.py::test_no_commit_in_a_scratch_repo_starts_gc_maintenance_or_repack` traces every git process under the session's config. It asserts three commits happened, so the check can't pass without tracing anything, and it asserts no housekeeping process started. It is marked `portable`.
  - `tests/test_session_temp.py` runs a real pytest session. Its end-of-session cleanup removes a finished session's folder and leaves a live session's `.lock` folder alone. The notes say it fails when the lock is deleted. I didn't run it myself.
- Skipping `--basetemp` and `TMPDIR` is justified. The folders were already safe, and changing `check.sh` would have bought nothing. This also meets the intent's own allowance for a different cause.
- The gate record `build/round-1.gate.md` is PASS (`./check.sh`, exit 0). I ran no tests myself.
- NIT: tests/test_session_temp.py:17: the test builds its folder name with `getpass.getuser()`, while pytest uses its own `get_user()`. They can differ on an odd environment, which would make the test fail wrongly. Building it from the `pytest-of-*` folder the session actually created would be more robust. {robustness S low}
