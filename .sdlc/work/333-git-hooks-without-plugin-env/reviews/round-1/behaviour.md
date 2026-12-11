VERDICT: PASS

## Notes

**End-to-end path.** I ran a scratch host with a fake `python` first on `PATH`, a bare remote and `push = ["close"]`. Nine logging hooks covered pre-commit, commit-msg, post-commit, post-checkout, post-merge, pre-push, post-rewrite, pre-rebase and reference-transaction. Through `uv run --script` I ran `new --worktree`, `inbox-commit`, `base`, `ship` and `close`, which pushes.

- **With this change:** all five commands exit 0, and every hook line shows `the-persons-python`.
- **With the base branch's scripts (`HEAD`, since the build is uncommitted):** all five also exit 0, but every hook gets an interpreter under uv's cache. That is the bug reproduced.
- **Git's behaviour:** each hook fired the same number of times in both runs, and the commit subjects match.

**Spec's tests.** The five named tests for R1, R2, R3, R5 and R6 pass. The gate record `build/round-1.gate.md` is green, with `Scope: round`.

**checks.md.** The change folder has none, so there is no acceptance check to predict.

**Not run here:**
- A real factory landing. The factory's git calls rest on the R6 test, not on an end-to-end run.
- `release` and `publish`. Their git calls rest on the static test.
- Windows. The hook run was on macOS only.
- The spec's last Verification item, ship, close and landing on a real host through the installed plugin, is the person's.

## Evidence

$ cd <path-to-clone> && uv run --group dev pytest -q -p no:cacheprovider tests/test_adoption.py::test_a_git_hook_finds_the_persons_python tests/test_windows.py::test_git_env_is_host_env_with_its_overrides tests/test_windows.py::test_the_copies_of_host_env_are_sdlc_s tests/test_modules.py::test_every_git_call_gets_git_env tests/test_land.py::test_the_factory_s_git_calls_get_git_env
$ sh <tmp>/tmp.eqtwWKFfVR/e2e.sh <path-to-clone> <tmp>/tmp.eqtwWKFfVR/after
$ sh <tmp>/tmp.eqtwWKFfVR/e2e.sh <tmp>/tmp.eqtwWKFfVR/before <tmp>/tmp.eqtwWKFfVR/base-run
