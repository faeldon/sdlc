VERDICT: PASS

The change matches the intent. `test_this_repos_register_reads_clean` now checks `sdlc.register_backend(ROOT)` first. That call reads the base branch's config and makes no network call. When the backend is `issues`, the test skips with a reason, and when it is a file, the test runs as before. I read the diff and the gate record, `build/round-1.gate.md`, which is PASS. I did not rerun the test.

## Notes
- Done well: the builder reproduced the CI failure in a fresh clone with a failing `gh` stub and no `GH_TOKEN`. It also showed that the file-register case still fails on a bad entry, and that the skip check is what keeps the test off GitHub. The clone was needed because the shared register cache hid the failure on the dev machine.
- I grepped `tests/` for other tests that read this repo's register through `ROOT`. Only this one does, so no other test needed the same guard.
- The builder did not run the whole suite with `gh` signed out. The grep above covers the gap.
- Commands run: `git diff`, `git status`, and greps. I ran no tests.
