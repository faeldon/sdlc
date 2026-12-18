VERDICT: PASS

- FINDING: The intent's leading suspect, shared pytest temp folders, is ruled out in `notes.md`. The build found the cause to be git's detached `maintenance run --auto`, which 420 already turned off. All four reds ran on trees without 420's config, so the intent's "even after 420" does not hold. The change therefore adds only tests and no fix: `check.sh` and `conftest.py` are untouched, and no `--basetemp` or `TMPDIR` is added. This departs from the intent's Outcome "isolate each gate". The person should see that at landing.

## Notes

**End-to-end path.** The intent is Tier 1, and its Approach names no user command. The closest path is the change's own tests, so I ran only those. I did not rerun the gate. The gate record is `build/round-1.gate.md`: PASS, `./check.sh`, exit 0, 502 s.

**New tests.**
- `tests/test_session_temp.py` starts a real pytest session beside a live session's locked folder and an unlocked finished one. The session's cleanup removes the finished folder and leaves the live scratch repo alone. This backs the note that shared temp folders are safe.
- `test_no_commit_in_a_scratch_repo_starts_gc_maintenance_or_repack` in `tests/test_git_harness.py` traces three commits in a scratch repo. It asserts that no gc, maintenance, repack or prune process starts. It is marked `portable`, so the Windows job runs it.
- All 6 tests in those two files pass. The existing 420 tests are unchanged.

**Outcome items.**
- The cause is named in `notes.md` with trace evidence. I did not rerun that evidence.
- The "fails before the fix" item can't apply, because no fix was made. The new tests pin the cause's absence under 420's config.
- The constraints hold, and no retry was added.

**`checks.md`.** The change has no `checks.md`, so there is nothing to read or run.

I ran nothing that couldn't run.

## Evidence

```
$ uv run --group dev pytest tests/test_session_temp.py tests/test_git_harness.py -q -n 2
```
