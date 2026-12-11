---
id: 333
slug: git-hooks-without-plugin-env
tier: 2
impact: patch
stage: shipped
created: 2026-12-11
opened: 2026-12-11T03:52Z
updated: 2026-12-11
shipped: 2026-12-11
idea: 2026-12-11-2
depends_on: []
serves: [O1, O6]
origin: self
fixes: [2026-12-11-2]
---

# 333 — A host's git hooks run in the person's environment, not the plugin's own

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Bug 2026-12-11-2, found by the review of 332-host-commands-without-plugin-env. 332 gave both
scripts one rule, `host_env()` in `scripts/sdlc.py` (pinned in `factory.py` and the command
tracker), which takes the plugin's own `uv` environment (its `VIRTUAL_ENV` and its entries on
`PATH`) out of every host command and agent session they start. It covered only the commands run
through `_sh(...)`, and the scripts' own runs of themselves.

The scripts' own `git` calls still pass the plugin's environment on, and git runs the host's hooks
with the environment it was given. So a host whose `pre-commit`, `commit-msg`, `pre-push`,
`post-merge`, `post-checkout`, `post-rewrite` or `pre-rebase` hook calls a bare `python` gets the
plugin's interpreter, with none of the host's packages, and the hook fails where it passes in the
person's shell. The calls that fire hooks are the ones that write: ship's commit, close's merge,
its `Close` and `Drop` commits and its push (`scripts/closing.py`, around line 791), `new`'s
`worktree add` and branch, `base` and `resolve`'s rebase, `inbox-commit`, release's commit, tag and
push, and in the factory the landing's commit, `rebase --onto`, `reset --keep`, `rebase --continue`
and `fresh` (`plugins/factory/scripts/landing.py`, `factory.py`). A failing hook stops ship, close,
a landing or a release, on a change nothing is wrong with, and a factory landing would read it as
a refusal.

This repo never sees it: its hooks, if any, don't call a bare `python` from the plugin's
environment.

## Outcome

- Every `git` call either script makes runs with `host_env()`'s environment (plus whatever that
  call sets over it, such as `GIT_TERMINAL_PROMPT`), so a hook git fires finds the person's
  `python`, not the plugin's, on POSIX and on Windows.
- One place in each script builds a git call's environment, and a test fails when a `git`
  subprocess in `scripts/` or `plugins/factory/scripts/` doesn't take it, as 332's test does for
  `_sh(...)`.
- A test makes a real commit through the script's own path (ship's commit, or close's) in a scratch
  repo whose `pre-commit` hook calls a bare `python` that a fake on `PATH` answers, started the way
  `uv run --script` starts it, and shows the hook got the fake; it fails without the change.
- Git's own behaviour is unchanged: the same calls, the same arguments, the same output read, and
  this repo's gate, cases and landing behave as today.
- **Moves O1:** a host with Python hooks gets from setup to a closed change without rewriting its
  hooks around the plugin.
- **Moves O6:** a factory landing on such a host stops for what needs the person, not for a hook
  the plugin broke.

## Affected

- **Area:** how both scripts run `git`
- **Files & components:** `scripts/sdlc.py` (its git helpers and every direct `subprocess.run(["git",
  …])`), `scripts/closing.py`, `scripts/upstream.py`, `scripts/updates.py` and the other modules
  bound to `sdlc.py` that call git, `plugins/factory/scripts/factory.py` (`_git_call()`, the memo)
  and `landing.py` (`_git_run()`), `tests/`
- **Downstream:** every ship, close, drop, release, publish, landing, train and `fresh` on a host
  with git hooks
- **Contracts:** "Never write `main` into a git call" (`test_no_git_call_names_main_itself`);
  "Every git step is one git refuses when something would be lost"; the git memo's rule that a
  write empties it (310, 326); `child_env()` and `host_env()` as the one environment builders
  (293, 332); "The scripts run on Windows" (`encoding=` on every text-mode run); `closing.py` and
  `landing.py` are `[review] sensitive`

## Constraints

- Only the plugin's own environment leaves a git call: `GIT_*` variables, `HOME`, the person's
  `PATH` order and every other variable reach git as before.
- No git call changes what it runs, its arguments, or how its output is read; the memo still keeps
  and forgets exactly what it did.
- No new subprocess, and no hook is skipped (`--no-verify` stays as rare as it is now).

## Open questions

- ~~Is it simpler and as safe to give every git call `host_env()`, or only those that can fire a
  hook?~~ Resolved: every git call, through `git_env()`; `core.fsmonitor` and
  `reference-transaction` hooks fire on reads and ref updates too, and "every call" is what a
  static test checks (spec R1, R3).
- ~~Do the factory's git calls get it from `factory.py`'s pinned copy, or through `child_env()`,
  and does the memo's key still hold?~~ Resolved: a pinned `git_env()` copy in `factory.py`; the
  memo's key is unchanged (spec R2, R6, R7).
