---
id: 334
slug: pin-git-call-overrides
tier: 1
impact: none
stage: shipped
created: 2026-12-11
opened: 2026-12-11T06:37Z
updated: 2026-12-11
shipped: 2026-12-11
idea: 2026-12-11-3
depends_on: []
serves: [O2]
origin: self
---

# 334 — A git call that drops the value it sets over `git_env()` fails a test

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

333 gave every git call the scripts make `git_env()`, with the values a call sets laid over it:
`GIT_EDITOR=true` on core's resolve rebase and its `_go_on()`, and on the landing's three rebases
(`landing._rebase_settling()` and `cmd_resolve()`'s `rebase --continue`); `GIT_TERMINAL_PROMPT=0`
on the push, the notes fetch (`sdlc.py` `_fetch_notes`) and the update check (`updates.py`'s
`ls-remote`); `GIT_INDEX_FILE` and `GIT_LFS_SKIP_SMUDGE=1` on `_base_tree()`.
`test_each_git_call_keeps_its_overrides` (`tests/test_modules.py`) pins where each value is set
and where `git_env()` receives it, but not the calls that pass it from one to the other. So any of
these still passes the suite: a landing rebase that stops passing `env=env`, `_go_on(tree, {})` in
place of its override, `git_env()` with no override at the notes fetch or the update check (only
`tests/test_push.py` asserts `GIT_TERMINAL_PROMPT`, for the push alone), and `_base_tree()`
without `GIT_LFS_SKIP_SMUDGE` (nothing asserts it).

The resolve and train tests don't catch a lost `GIT_EDITOR` either: they inherit the shell's
`GIT_EDITOR`, and a session that already sets `GIT_EDITOR=true` (as this one does) hides the
loss. Without the override, a `rebase --continue` in a person's shell opens their editor and the
landing hangs on it.

## Outcome

- Each of those call sites has a test that fails when its override is dropped or emptied: the
  landing's three rebases and core's `_go_on()` (`GIT_EDITOR`), the push, the notes fetch and the
  update check (`GIT_TERMINAL_PROMPT`), and `_base_tree()` (`GIT_INDEX_FILE`,
  `GIT_LFS_SKIP_SMUDGE`).
- The resolve and train tests that drive a real `rebase --continue` run with `GIT_EDITOR` set to a
  command that fails (`false`), so a rebase that lost its own `GIT_EDITOR=true` fails them.
- No script changes: only tests. Every test in the suite still passes.
- **Moves O2:** a landing or resolve can't quietly start hanging on an editor, and lose its place,
  because a later edit dropped one value from one call.

## Approach

Tests only, in `tests/test_modules.py` beside `test_each_git_call_keeps_its_overrides`, and the
`GIT_EDITOR` setting in the tests that already drive rebases.

1. Pin each override where it is passed, not only where it is set: extend the static test with a
   table, function by function (`landing._rebase_settling`, `landing.cmd_resolve`, `sdlc._go_on`'s
   callers, `sdlc._fetch_notes`, `updates`' `ls-remote` call, `sdlc._base_tree`, the push), of the
   `env=` expression each git call there passes and the override dict that reaches `git_env()`,
   read from the AST, and fail when a row's call passes nothing, `{}`, or a dict missing its key.
2. Where the static form can't follow the value (a variable passed through), add a behavioural
   check instead, as 333's R6 test does: monkeypatch `subprocess.run` to record `env`, call the
   function on a scratch repo, and assert the recorded env holds the override.
3. In the resolve and train tests that run `rebase --continue` for real (`tests/test_resolve.py`,
   `tests/test_train.py`), set `GIT_EDITOR=false` in the test's environment (monkeypatch), so the
   call's own `GIT_EDITOR=true` is what lets the rebase finish.
4. Check each new assertion can fail: drop the override at each site in turn, run the test, see it
   go red, then put the override back. Record which site each test caught in the change's notes.
