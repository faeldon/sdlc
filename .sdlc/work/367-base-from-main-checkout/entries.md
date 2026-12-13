# 367-base-from-main-checkout — entries

## [2026-12-14-15] [bug] `sdlc.py context` run from a worktree takes its default base from that worktree's config

Found by the review of 367-base-from-main-checkout.
pre-existing: scripts/sdlc.py:12135: `cmd_context()` takes its default base from `load_config(root)`, which reads the config of whatever checkout it is given. From a change's worktree, the change's own `[git] base` picks what the context-doc list is diffed against. I read this in the code and did not run it.

Severity: low
Paths: scripts/sdlc.py
