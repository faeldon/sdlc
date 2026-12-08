---
id: 315
slug: encoding-on-windows
tier: 1
impact: patch
stage: shipped
created: 2026-12-08
opened: 2026-12-08T00:32Z
updated: 2026-12-08
shipped: 2026-12-08
idea: [2026-12-08-12, 2026-11-21-37, 2026-12-07-33]
depends_on:
serves: [O2]
origin: self
fixes: [2026-12-08-12]
---

# 315 — Text read on Windows names its encoding, in the tests' helpers and factory_records.py's readers

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The repo's rule is that text is read and written as UTF-8 by name, since Windows' default is the
locale's code page (AGENTS.md, *The scripts run on Windows*). Three places fall short of it:

- `tests/test_sdlc.py`'s `_git()` helper runs `subprocess.run(text=True)` with no
  `encoding="utf-8"`, so on Windows it decodes git's output as cp1252.
  `test_mark_spec_records_the_blob_of_spec_md` (portable, added by 307) reads a spec holding "—"
  back through `git cat-file` and fails, so CI's Windows job on `main` has been red since
  bddbcc16 (Close 307-retro-figure-gaps); line 3256 of the same file also writes a spec without
  `newline="\n"` (2026-12-08-12).
- `tests/test_windows.py`'s `test_every_portable_test_names_its_encoding` checks a portable test's
  own reads and writes, but not the helpers it calls, which is how `_git()` got past it: 275
  `read_text`/`write_text` calls in non-portable tests and helpers name no encoding, and a helper a
  portable test calls is not caught (2026-11-21-37).
- `scripts/factory_records.py` reads a file-or-empty in several places (`reading()` and the
  readers near lines 587, 617, 672 and 1410), some without `errors="replace"`, each with its own
  copy of the read (2026-12-07-33).

## Outcome

- CI's Windows job on `main` is green again: `_git()` decodes as UTF-8, and line 3256 writes with
  `newline="\n"`.
- `tests/test_windows.py` also checks each module-level helper a portable test calls, in the same
  test file and in `tests/conftest.py`, for a text read, write or `subprocess.run` with no
  `encoding=` (or `newline=` on a write), and a test shows it catches one; every helper it finds
  today names its encoding.
- `factory_records.py`'s file-or-empty reads go through one helper that reads UTF-8 with
  `errors="replace"`, where each caller's error handling allows it; one whose handling differs
  keeps its own read and says why.
- **Moves O2:** a host on Windows gets the same text the plugin wrote, and the check that keeps it
  so covers what portable tests run.

## Affected

- **Area:** the tests' helpers, the Windows check, and core's copies of the factory's record readers
- **Files & components:** `tests/test_sdlc.py`, `tests/test_windows.py`, `tests/conftest.py`,
  other test files whose helpers a portable test calls, `scripts/factory_records.py`
- **Downstream:** CI's Windows job; every core reader of a factory run's files (`status`, the board,
  close, the hand gate) through `factory_records.py`
- **Contracts:** *The scripts run on Windows*; `factory_records.py`'s copies of `factory.py`'s
  parsing are pinned by `tests/test_modules.py`, so a read helper must leave what they parse alone

## Constraints

- No test is skipped or loosened to make the check pass; a helper is fixed instead.
- `factory_records.py` stays pure (no subprocess, no import of `sdlc.py`), and every pinned copy
  keeps its pin.

## Open questions

- How far does "a helper a portable test calls" reach: the same file and `conftest.py`, or
  anything imported?

## Approach

Add `encoding="utf-8", errors="replace"` to `_git()` in `tests/test_sdlc.py` and `newline="\n"`
to line 3256's write. Extend `tests/test_windows.py`: for each portable test, collect the
module-level functions it calls in its own file and in `tests/conftest.py` (by AST), and apply the
same unencoded-text check to their bodies; add a test that a planted unencoded helper is caught;
fix every helper it then finds. In `scripts/factory_records.py`, add one `_read_text(path)` that
returns the file's text (UTF-8, `errors="replace"`) or `""`, and route each file-or-empty reader
through it where its handling matches, noting any that stay apart. Run the gate.
