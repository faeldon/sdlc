DECISION: READY

**Why:** The change does what the intent asks. `test_this_repos_register_reads_clean` now checks `sdlc.register_backend(ROOT)` first. It skips when the register is on GitHub issues and runs as before when the register is a file. The builder reproduced the CI failure in a fresh clone, with `gh` failing and `GH_TOKEN` unset, and showed the test no longer reaches GitHub. It also showed a bad entry in a file register still fails the test. Both reviewers returned PASS, the gate passed, and the diff is one test file, with no workflow, script or doc change.

**Open items**
- None. Both rounds are `VERDICT: PASS` with no CHANGE items.

**Decisions to confirm**
- None. There is no `decisions.md`, so no blocking decision or default is open.

**What the person should see at the landing**
- SHOWN: the test now skips, rather than runs, on this repo's register, which is on GitHub issues. Each entry is checked when it is filed, by `inbox-commit`'s `entry_problems()`. The file-register check is kept for a checkout whose register is a file.
- SHOWN: the builder did not run the whole suite with `gh` signed out. Both it and the code reviewer grepped `tests/` and found no other test that reads this repo's live register. Only the run on `main` after landing will confirm CI is green.

**A check only the person runs**
- PERSON: after the landing, confirm the `check` workflow's `linux` job is green on the base branch. Whoever lands it can look at the Actions tab.

**For the person at ship**
- Look first at the 7-line addition in `tests/test_nits.py`: the `register_backend` guard, its skip reason and `import pytest`.
- No published interface is touched, and `.github/workflows/check.yml` is unchanged.

- IMPACT: none — only a test changed, and nothing a release holder receives is different.

**Undone items:** none. There is no `notes.md`, so no `- UNDONE:` lines.
