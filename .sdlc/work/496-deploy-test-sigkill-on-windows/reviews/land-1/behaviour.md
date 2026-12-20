VERDICT: PASS

The change patches `signal.SIGKILL` in the posix case, as the Approach says. That case now asserts `(4321, 9)`, so it also checks which signal is sent. No script file changed. The test passes in both cases on macOS. I could not run it on Windows, where the bug showed up. The patch uses `raising=False`, which is what lets it stand in for a missing `SIGKILL` there.

## Notes
- `checks.md` does not exist for this change, so I read no checks.
- The gate's record is `build/round-1.gate.md`. I did not run the gate again.
- I did not repeat the Approach's throwaway proof (delete `SIGKILL` with the patch left out). That proof was a build-time step.

## Evidence
```
$ uv run --group dev pytest tests/test_deploy.py::test_the_deploy_starts_in_a_group_of_its_own -q -p no:xdist
```
