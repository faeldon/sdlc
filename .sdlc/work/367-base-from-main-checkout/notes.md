# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## Callers of `_base()`

All 44 callers (`factory.py`, `landing.py`, `autopilot.py`; `holding.py` and `parking.py` reach it
through `factory.`) mean the branch a change lands on; none means the change's own branch, so no
caller's meaning changed. `run_probe()` already passed `main_checkout(worktree)`; that is now
redundant but harmless, and left as it is.

## No pinned copy

Core has no copy of `_base()`, and no test pins one, so there was no pin to keep.

## Core's matching reader

Core's policy readers take `[git] base` from the main checkout already: `_risk_report()`
(`[review]` lists), `cmd_gate()` (the hand gate's check, through `_config_at()`) and the cases
read `load_config(main_root(root))` or `load_config(home)`, so they have no such hole.

- [x] A few core readers still take `[git] base` from the checkout they're given → dropped: its `cmd_context()` part is filed by the pre-existing item below, its claim that ship's doc list could shrink is wrong because `preflight` passes the main checkout's base, and the builder reports that `setup_uncommitted()` and `analyze()` read no policy table
  (`load_config(root)`, which reads `root`'s on-disk `.sdlc/config.toml`): `cmd_context()`'s
  default base, `setup_uncommitted()` and `analyze()`. None of them reads a policy table, but
  `cmd_context()` run from a worktree diffs against the base its config names, so a change could
  shrink the list of context docs ship checks. This change leaves them alone (the intent says not
  to widen it); whether each should read `main_root()` is a question for a change of its own.

- [x] pre-existing: scripts/sdlc.py:12135: `cmd_context()` takes its default base from `load_config(root)`, which reads the config of whatever checkout it is given. From a change's worktree, the change's own `[git] base` picks what the context-doc list is diffed against. I read this in the code and did not run it. → bug: 2026-12-14-15
