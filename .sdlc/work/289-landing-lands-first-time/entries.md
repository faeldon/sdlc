# 289-landing-lands-first-time — entries

## [2026-12-07-17] [nit] `_conflict_stages()` drops the mode, so `_replay()` can write through a symlink at a conflicted path

Keep the mode from `ls-files -u` and don't replay a path that is a symlink (mode 120000): `write_bytes` follows one out of the worktree.
Theme: robustness
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 289-landing-lands-first-time (contract)
