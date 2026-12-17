VERDICT: PASS

The diff changes only `tests/conftest.py` and adds `tests/test_git_harness.py`. It has no production code, command, key or path changes. None of the four docs mention `git_identity`, `gc.auto`, `CalledProcessError` or the test suite's global git config, so none of them says anything the diff makes false. A grep for those terms across all four returned nothing.

## Notes
- The new test-harness behaviour is the session's `gc.auto = 0` and `maintenance.auto = false`, plus a hook that shows stderr in a failure report. It is a test-internal convention. It doesn't meet the bar for a new doc line, and `tests/conftest.py` can say it in a comment.
- Done well: the change stays inside the test suite, so no host-facing contract in REFERENCE.md moves.
- I read `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, and ran a grep over them for the terms above. I also read `intent.md` and the diff stat. I didn't read the full diff, `spec.md` or `plan.md`. A Tier 1 change has only `intent.md`, and the diff stat shows no production file.
