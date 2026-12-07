# 300-evidence-path-placeholder — entries

## [2026-12-07-29] [bug] _placeholders() misses a main checkout path that goes through a symlink

Found by the review of 300-evidence-path-placeholder.
pre-existing: plugins/factory/scripts/factory.py:4298: `_placeholders()`, given a worktree, doesn't write the main checkout's path as `<path-to-clone>` when that path goes through a symlink. In a scratch repo the path through the link came out as `<tmp>/…/link/repo/x`, while the resolved path came out as `<path-to-clone>/x`.

Severity: low
Paths: plugins/factory/scripts/factory.py
