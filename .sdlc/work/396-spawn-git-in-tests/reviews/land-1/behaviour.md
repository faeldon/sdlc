VERDICT: PASS

The change does what the intent's Outcome says. All 39 pins in `tests/test_spawn_git.py` pass on macOS. The wrapper in `tests/conftest.py` matches the Approach. It patches `Popen.__init__` on the class, resolves `git` on the call's own `PATH`, and passes through every call carrying an excluded argument. It installs only on darwin with `SDLC_TESTS_FORK_GIT` not set to `1`, and a second import doesn't wrap it again.

## Notes
- `checks.md` doesn't exist for this change (Tier 1), so there is nothing to read or predict.
- The gate record `build/land-1.gate.md` reads `GATE: PASS` for `./check.sh`. I didn't run the whole suite again.
- `notes.md` records four alternated runs with the switch off and on. Mean wall is 773.9 s off against 501.9 s on, 35.1% lower, which clears the 15% bar. 99.7% of git starts took `posix_spawn`.
- I didn't re-measure the timings or the Linux and Windows `portable` runs. I relied on the notes and the gate record for those.

## Evidence
$ uv run --quiet --group dev pytest tests/test_spawn_git.py -q -n 2
