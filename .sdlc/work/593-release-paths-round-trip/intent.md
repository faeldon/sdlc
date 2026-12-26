---
id: 593
slug: release-paths-round-trip
tier: 1
impact: patch
stage: shipped
created: 2026-12-26
opened: 2026-12-26T03:54Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-24-10
depends_on: [584, 585, 586, 588, 590]
serves: [O2]
origin: self
fixes: [2026-12-24-10]
---

# 593 — A tracked name that isn't UTF-8 no longer stops a release partway

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Left undone by 543-release-removes-a-closed-proposals-branch and filed as bug 2026-12-24-10
(severity high): a tracked file whose name isn't UTF-8 stops a release partway, with its files
edited. `_tracked_changes()` (`scripts/sdlc.py`) reads `git diff --name-only -z HEAD` through
`_git()`, which decodes strictly as UTF-8 and catches only `CalledProcessError` and
`FileNotFoundError`, so the `UnicodeDecodeError` escapes. An `after_bump` that stages such a file
(`git add -A`), or a `prepare` that touches one, raises in `_after_bump()` or `_prepare()` after the
release has already edited its own files, locally or through a pull request. 543 made `_others()`
read with `errors="replace"`, which stops the raise but not the harm here: these paths go back to
git (`_put_back()`, `git add -- <files>`, `ls-tree … -- <files>`, `read-tree` and `add -f` in
`closing.py`'s proposed release), so a replaced byte names a file that doesn't exist. As the entry
says: "Reading it with replacement characters isn't enough: the paths go back to git to be added
and put back, so they have to round-trip."

- **Moves O2:** a release that stops partway leaves the base branch's checkout with edited files a
  person has to put back by hand.

## Outcome

- A release whose `after_bump` stages, or whose `prepare` touches, a tracked file named with bytes
  that aren't UTF-8 completes as one with a UTF-8 name would: the file is committed, or put back and
  refused, as today's rules say, locally and through a pull request.
- Every path list a release reads from git and hands back to git round-trips byte for byte: read
  with `errors="surrogateescape"`, passed back as the same `str`.
- A test makes such a file in a scratch repo (POSIX only; marked to skip where the filesystem
  refuses the name) and runs a release through `after_bump` and through `prepare`; it fails on
  today's code.
- What the release prints (its JSON report, its question, the commit message) shows such a name
  without raising.

## Adds or removes

Adds one way to read a NUL-separated path list from git that round-trips, used wherever a release
reads paths it hands back, in place of `_git()`'s strict decode and `_others()`'s `replace`. It
removes the `replace` reading from `_others()`, whose lossy names can't match the round-tripped
ones the release compares them with (`closing.py`'s `strays`). Changing `_git()` itself to
`surrogateescape` everywhere was considered and is left out: it is every git call in the plugin,
and most of its output is shown, not handed back.

## Affected

- **Area:** releasing.
- **Files & components:** `scripts/sdlc.py` (`_tracked_changes()`, `_others()`, `_put_back()`,
  `_restore_release()`, `_after_bump()`, `_prepare()`, the release commit's `git add`),
  `scripts/closing.py`'s proposed release (`read-tree`, `add -f`, `strays`), and their tests.
- **Downstream:** every host's `/sdlc:release`, local and through a pull request.
- **Contracts:** `scripts/closing.py` is `[review] sensitive`; `_release_refusals()`'s rule that a
  release starts from a checkout with no uncommitted tracked changes stays; the Windows rules (every
  text-mode `subprocess.run` names `encoding="utf-8"`, a path compared with git's output is
  `as_posix()`).

## Constraints

- No release commits a file the rules don't already let it commit; only names change how they are
  read.
- A test that makes a non-UTF-8 name is never `portable`: Windows and some macOS filesystems refuse
  such names.
- JSON output escapes a surrogate rather than raising (`ensure_ascii`, or an explicit escape where
  output is printed raw).

## Open questions

- Does the release commit's message or changelog list file names? If one does, how is a non-UTF-8
  name shown there? Recommended: escaped, as `git` itself quotes it with `core.quotePath`.

## Approach

Add `_git_paths(home, *args) -> list[str] | None` beside `_git()`: runs git with `-z` output,
`encoding="utf-8", errors="surrogateescape"`, and returns the NUL-split names (None when git fails).
Use it in `_tracked_changes()`, `_others()` (dropping `replace`), `_put_back()`'s and
`_restore_release()`'s `ls-tree`, and wherever `closing.py`'s proposed release reads names it
compares or hands back. Names stay `str` with surrogates, which `subprocess` (`os.fsencode`) and
`pathlib` turn back into the original bytes on POSIX. Check every place a release prints or writes
a name (its JSON, its question, the commit message, `changelog`), and escape a surrogate there. Add
the scratch-repo test for `after_bump` and `prepare`, locally and through `closing._release_pr()`'s
path, skipped where the filesystem refuses the name.
