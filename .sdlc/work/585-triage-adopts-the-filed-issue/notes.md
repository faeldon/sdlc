# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## Left undone

- [x] `trackers/github.py`'s `_gh()` sends a body through text-mode stdin, which on Windows turns → seed: 2026-12-26-30
  each `\n` into `\r\n`. A filer's body written in GitHub's web form already holds `\r\n`, so on a
  Windows machine `adopt()`'s splice and `sync()`'s kept text would reach GitHub as `\r\r\n`,
  not byte for byte (R7, R8). Before this change, no body the tracker sent held a filer's text.
  Sending stdin as bytes (`input=body.encode("utf-8")`, no `encoding=`) in `_gh()` would close it,
  for every body the tracker sends.
