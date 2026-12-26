---
id: 612
slug: tracker-sends-bodies-as-bytes
tier: 1
impact: patch
stage: shipped
created: 2026-12-26
opened: 2026-12-26T13:23Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-26-30
depends_on: []
serves: none
origin: self
---

# 612 — The GitHub tracker sends a body byte for byte, on Windows too

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`scripts/trackers/github.py`'s `_gh()` runs `gh` in text mode (`encoding="utf-8"`) and hands it a
body as `input=`. On Windows, a text-mode stdin turns each `\n` it writes into `\r\n`. Until
585-triage-adopts-the-filed-issue, every body the tracker sent was rendered by the plugin, so this
only added a `\r` the plugin never reads back. Since 585, `adopt()` splices a filer's own text into
the issue body and `sync()` keeps it. A body written in GitHub's web form already holds `\r\n`, so
on a Windows machine that text reaches GitHub as `\r\r\n`, not byte for byte as 585's R7 and R8
require. The issue's text changes each time it is synced from Windows.

Left undone by 585 and carried forward when it landed (its `notes.md`).

## Outcome

- Every body `_gh()` sends reaches `gh`'s stdin as the exact UTF-8 bytes of the string the tracker
  built, on every platform: no `\n` becomes `\r\n`, and a `\r\n` already in it stays as it is.
- What `_gh()` returns is unchanged for every caller: `stdout` and `stderr` are still `str`, decoded
  as UTF-8 as today, and `returncode` is the same.
- A test, marked `portable` so CI's Windows job runs it, sends a body holding both `\n` and `\r\n`
  through `_gh()` to a fake `gh` that writes its stdin's bytes back, and fails on today's code under
  Windows' newline translation.
- `./check.sh` passes, `test_every_text_subprocess_names_its_encoding` included.

## Adds or removes

It changes one call's mode, from text to bytes, and adds a test. Nothing could be removed instead:
the body has to reach `gh`, and stdin is how `gh` takes it.

## Affected

- **Area:** the GitHub tracker's one call to `gh`.
- **Files & components:** `scripts/trackers/github.py` (`_gh()`), and a test beside the tracker's
  existing ones.
- **Downstream:** every issue and comment the tracker writes: `sync`, archive at close, `adopt()`,
  `propose()`, and the register's issues through it.
- **Contracts:** the Windows invariants (AGENTS.md): every text-mode `subprocess.run` names
  `encoding="utf-8"`. A bytes-mode call names none and decodes its output itself.

## Constraints

- `scripts/trackers/` is a `[review] sensitive` path.
- No caller of `_gh()` may change: the return value keeps its `str` fields.
- Output is decoded as UTF-8 as today; where today's text mode would turn a `\r\n` in `gh`'s output
  into `\n`, the decoded output does the same, so nothing reading it sees a difference.

## Open questions

None.

## Approach

In `_gh()`, pass `input=stdin.encode("utf-8")` (or `None`) with no `encoding=`, then decode
`stdout` and `stderr` as UTF-8 and translate `\r\n` to `\n` as text mode does, returning a
`CompletedProcess` with the same `args`, `returncode` and `str` output. Test it with a fake `gh`
on `PATH`, in the style of the tracker's existing tests, checking the bytes the fake received; mark
it `portable`.
