---
id: 617
slug: release-paths-stay-literal
tier: 1
impact: patch
stage: shipped
created: 2026-12-27
opened: 2026-12-26T22:25Z
updated: 2026-12-27
shipped: 2026-12-27
idea: [2026-12-26-43, 2026-12-26-44, 2026-12-26-45]
depends_on:
serves: [O2]
origin: self
---

# 617 — The release's paths stay literal, and no git error or child report can raise on a name

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

593-release-paths-round-trip made the release read and hand back a path that isn't UTF-8 byte for
byte, and left four things undone, each carried forward when it landed:

- **2026-12-26-45, the one that can leak a file.** A release hands each name in `report["files"]`
  to git as a pathspec, not a literal path: the proposed release's `add -f -- *report["files"]`
  (`scripts/closing.py:4089`, in its own index), the local release's `git add` in `commit()`
  (`scripts/sdlc.py:11072`), and `_put_back()`'s `reset`, `ls-tree` and `checkout`
  (`scripts/sdlc.py:10596–10598`). A tracked file named `*` or `[ab]` that `after_bump` or
  `prepare` changes then matches other files too: in a scratch repo, `add -f -- '*'` in a separate
  index also staged an ignored `secret.env`. The `swept` check compares only against
  `report["files"]`, so it misses that file, and the release commit pushes it to the remote.
  `_record_commit()` (`scripts/closing.py:4809`) and `_clear_checkout()`
  (`scripts/closing.py:5081–5086`) already pass `--literal-pathspecs`; these calls don't.
- **Nit 2026-12-26-46.** `_release_unready()` (`scripts/closing.py:3992`) reads `ls-tree … -z`
  through the strict `sdlc._git()` and splits on `\0` by hand: the one release-path read 593 left on
  the strict decode, so a name that isn't UTF-8 raises there. It also passes the names as pathspecs.
- **2026-12-26-43.** `_git()` (`scripts/sdlc.py:1238`) runs git with `encoding="utf-8"` and no
  `errors=`, so git's stderr is decoded strictly though `_git()` throws it away: any `_git()` call
  whose git error names a path with bytes that aren't UTF-8 raises `UnicodeDecodeError`, which
  `_git()` doesn't catch, instead of answering None.
- **2026-12-26-44.** `closing._handoff()` reparses a child's JSON and prints it with
  `json.dumps(out, indent=2, ensure_ascii=False)` (`scripts/closing.py:1125`), and its own report the
  same way (`:1135`), not through `sdlc._json_text()` (`scripts/sdlc.py:1279`): a `\udcXX` escape in
  the child's report reads back as a lone surrogate, and printing it raises. Close reads no such
  names today, so this is a guard, not a fix.

- **Moves O2:** a release never commits, or pushes, a file the person didn't change.

## Outcome

- Every git call that hands `report["files"]` (or names derived from it) to git, the five above and
  `_release_unready()`'s, reads each as a literal path (`--literal-pathspecs`): a tracked file named
  `*` or `[ab]` changed by `after_bump` stages, resets and checks out that file alone, and an ignored
  file beside it is never staged.
- `_release_unready()` reads its `ls-tree` through `sdlc._git_paths()`, so a name that isn't UTF-8
  neither raises nor is reported missing when it is committed.
- `_git()` answers None, never raises, when git fails with a message naming a path that isn't UTF-8;
  what it returns on success is unchanged.
- `_handoff()` prints both reports through `sdlc._json_text()`, so a child report holding a
  `\udcXX` escape prints as valid UTF-8 and reads back as the same name.
- Tests pin each: a glob-named file in a release (both the local and the proposed path) leaves an
  ignored file out of the commit; `_release_unready()` and `_git()` on a non-UTF-8 name; `_handoff()`
  on a child report holding a surrogate escape. Each fails on today's code.
- `./check.sh` passes.

## Adds or removes

Adds a flag to existing git calls and moves two prints and one read onto helpers 593 already added
(`_git_paths()`, `_json_text()`); it adds no new helper or rule. Making `GIT_LITERAL_PATHSPECS=1`
part of `git_env()` for every call would do it underneath, but many calls pass real pathspecs on
purpose (`:(exclude)…`, globs in `git ls-files`), so it is set only where a name list is handed on.

## Affected

- **Area:** the release (local and through a pull request) and close's hand-off to merged code.
- **Files & components:** `scripts/sdlc.py` (`_git()`, `_put_back()`, `commit()` in the release),
  `scripts/closing.py` (`_release_unready()`, the proposed release's index build, `_handoff()`),
  `tests/test_release.py`, `tests/test_release_pull_request.py`, and a close hand-off test.
- **Downstream:** every host that releases: the release commit and what it pushes. `scripts/closing.py`
  is a `[review] sensitive` path.
- **Contracts:** *Releasing: `unreleased()`* (the release commit takes only what it changed; this
  keeps it so); the Windows rules (`encoding="utf-8"` named on every text-mode run, kept).

## Constraints

- `_git()`'s answer on success, and its memo (`git_memo()`), stay exactly as they are: only a
  failing call's stderr is read leniently, or not decoded at all.
- No pathspec is made literal where a caller relies on pattern matching.

## Open questions

- Whether `plugins/factory/scripts/factory.py`'s `_git_call()` (line 815), which decodes strictly
  the same way, should change with `_git()`. The seed doesn't name it; left out unless the build
  finds it on a release path.

## Approach

Nits taken in: 2026-12-26-46.

In `scripts/sdlc.py`, give `_put_back()`'s `reset`, `ls-tree` and `checkout` and `commit()`'s `add`
a leading `--literal-pathspecs`, and in `scripts/closing.py` the proposed release's
`add -f -- *report["files"]` (its `_git_bytes` loop at `:4089`) and `_release_unready()`'s
`ls-tree`, which also moves to `sdlc._git_paths()` in place of `sdlc._git()` and the hand split.
In `_git()`, stop decoding stderr strictly: capture it as bytes or decode it with
`errors="replace"`, keeping stdout's strict decode and the memo unchanged, and catch nothing new.
In `_handoff()`, print both reports with `sdlc._json_text()`. Tests in `tests/test_release.py`
(beside 593's at `:1191–1260`), `tests/test_release_pull_request.py`, and the close hand-off tests,
each a scratch repo with a file named `*` (or a non-UTF-8 name) and an ignored file beside it.
