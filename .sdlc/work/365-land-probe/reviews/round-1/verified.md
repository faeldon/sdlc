- KEPT: security: C1: plugins/factory/scripts/landing.py:931 (`run_probe()`, cited as :524): the probe's base branch comes from the change's own `.sdlc/config.toml`, so a change can pick the tree its probe runs from and answer for itself; take the base from the main checkout, and test it
- KEPT: test: C2: tests/test_land.py: no test checks that an unread probe becomes a `probe` signal, makes `clear` false and stops `land --by auto`
- KEPT: test: C3: tests/test_land.py: the base branch never moves after the worktree is made, so no test can tell its tip from the merge base
- KEPT: behaviour: C4: plugins/factory/scripts/landing.py:931: a change that names its own branch as `[git] base` has its own edited probe script answer (same defect and fix as C1)
- KEPT: docs: C5: AGENTS.md:295-299: the rewritten sentence says `scope` and the probe are the host commands that no-prompt commands run, but the granted `gate`, `precheck` and `train` run host commands too

## Notes

- **What I ran:** only reads (`git status`, `git diff`, `grep`, `sed`). I ran no tests and didn't reproduce C4's scratch-host run. The gate record shows PASS (`./round-check.sh`, round scope).
- **C1 and C4:** `run_probe()` calls `factory._base(worktree)`, which reads `git.base` from that checkout's file on disk, so even an uncommitted edit counts. It then uses that ref for both `merge-base` and `rev-parse`. The command itself is safe because it comes from the base branch's config; only the tree it runs in is the change's choice. `_cases_report()` in `sdlc.py` takes its trunk from the main checkout.
- **For the builder, C1:** `land_signals()` and `cmd_land_check()` also call `factory._base(worktree)`, for the `behind` wording and `build_due()`. That code predates this change, so it isn't part of this rework.
- **C2:** no test contains `the host's probe didn't read`. The unread cases all stop at `probe_answer()` or `run_probe()`, and the only stubbed `run_probe` that reaches `land_signals()` returns a refusal.
- **C3:** `_probed()` commits `probe.sh` on `main` before it adds the worktree, and nothing commits to `main` afterwards in the two tests named. Some signal tests do move `main`, but their inline probe can't tell the two commits apart.
- **C5:** the build skill's `allowed-tools` grants `gate *` and `precheck *`, and the land skill's grants `train *`. The old sentence was limited to `READ_ONLY` commands, and the rewrite dropped that limit.
