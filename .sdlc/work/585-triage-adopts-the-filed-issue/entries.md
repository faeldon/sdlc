# 585-triage-adopts-the-filed-issue — entries

## [2026-12-26-30] [idea] Send the GitHub tracker's bodies as bytes so a filer's `\r\n` survives on Windows

Left undone by 585-triage-adopts-the-filed-issue, carried forward when it landed: `trackers/github.py`'s `_gh()` sends a body through text-mode stdin, which on Windows turns each `\n` into `\r\n`. A filer's body written in GitHub's web form already holds `\r\n`, so on a Windows machine `adopt()`'s splice and `sync()`'s kept text would reach GitHub as `\r\r\n`, not byte for byte (R7, R8). Before this change, no body the tracker sent held a filer's text. Sending stdin as bytes (`input=body.encode("utf-8")`, no `encoding=`) in `_gh()` would close it, for every body the tracker sends.
See .sdlc/work/585-triage-adopts-the-filed-issue/notes.md in its commit.
Raised 2026-12-26.
