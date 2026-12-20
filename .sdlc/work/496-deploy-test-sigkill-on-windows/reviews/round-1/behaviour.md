VERDICT: PASS

The change patches one more attribute in one test, as the Approach says. It adds a `signal` import and a `signal.SIGKILL` stand-in of 9, set with `raising=False`. It also makes the `killpg` recorder keep `(pid, sig)`, and the `posix` case now asserts `groups == [(4321, 9)]`. It touches no script.

- **Both cases pass on macOS.** `test_the_deploy_starts_in_a_group_of_its_own` ran the `posix` and `nt` cases: 2 passed.
- **The test can still fail.** I swapped the patch for `monkeypatch.delattr(signal, "SIGKILL")` in a throwaway copy of the test file. That copy is now deleted and the worktree is clean apart from the intended edit. The `posix` case then failed with the Windows error, `AttributeError: module 'signal' has no attribute 'SIGKILL'`, at `scripts/sdlc.py:5666`.
- **The `posix` case checks as much as before.** It still checks `killpg` and the absence of `taskkill`, and now also which signal is sent.
- **Not run:** the Windows CI job itself. This is a macOS machine, so the simulated missing `SIGKILL` stands in for it.

## Notes
- `checks.md` does not exist for this Tier 1 change, so there is no check to read or run.
- The gate record `build/round-1.gate.md` is PASS (`Scope: round`). I did not rerun the gate.
- My first read-only command exited 75 because the machine's slots were short. I ran it again and it worked.

## Evidence
```
$ uv run --group dev pytest tests/test_deploy.py::test_the_deploy_starts_in_a_group_of_its_own -q -p no:cacheprovider
$ cp /tmp/p496/test_deploy_nopatch.py tests/test_zz_nopatch.py && uv run --group dev pytest tests/test_zz_nopatch.py::test_the_deploy_starts_in_a_group_of_its_own -q -p no:cacheprovider 2>&1 | tail -8; rm -f tests/test_zz_nopatch.py; git status --short
```
