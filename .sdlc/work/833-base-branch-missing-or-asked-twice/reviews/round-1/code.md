VERDICT: PASS

The change does what the intent asks, and I found nothing that needs rework. I read the diff and the builder's report. I did not run any tests, and I took the gate's PASS from `build/round-1.gate.md` without rerunning it.

- **Retro crash:** `_workarounds()` now calls `_log_blocks()` only when there is a base branch, so the `TypeError` path is gone. The new `tests/test_retro.py` cases cover all three commands with the config committed, not committed, and with no commit.
- **One answer per repo:** `_trunk_key()` never starts git, and it falls back to the checkout's own key unless `_COMMON_DIRS` holds a common dir named `.git`. That keeps submodules and bare repos from sharing an answer, and the builder's tests cover both. `unset` is still never cached, and a worktree whose config names a base keeps it.
- **`_checkouts()`:** the new `_COMMON_DIRS.setdefault` is guarded by `is_dir()` on the main checkout's `.git` and on each listed path. It never overwrites an entry that is already recorded.
- **`_docs_lists_at()`:** it now reads the config first and probes the branch only when the read fails, as `_config_at()` does. A missing branch still gives None. A branch with no config, or one that won't parse, still gives the defaults.
- **Board:** `_copy_only()` now clears `_TRUNKS` as well as `_BASE_CONFIGS`, so a renamed base shows without a restart.
- **Comments:** the diff adds no new code comments beyond docstring updates.
- **Evidence record:** I did not check `build/round-1.evidence.md` against the report's evidence section.

## Notes
- **Done well:** the builder broke each fix on purpose and saw its tests fail first. The test that pins `preflight`'s git-process count (`PREFLIGHT_GITS`) shows the saving directly (15 processes, against 19 before).
- **Nothing run:** no tests and no other commands beyond reading the diff.
