# 558-register-on-github-issues — entries

Retire 2026-12-25-1: taken in by 558-register-on-github-issues
Retire 2026-12-25-3: taken in by 558-register-on-github-issues
Retire 2026-12-25-4: taken in by 558-register-on-github-issues

## [2026-12-26-2] [idea] Prove or drop `_Run.once()`'s two skips with a lagging-listing test

Left undone by 558-register-on-github-issues, carried forward when it landed: R8's `_Run.once()` skips a `done` write and looks for a `sending` one on GitHub, but neither is what the rerun tests rest on: the fresh read in `plan()` already shows a landed holder or comment (so it is `skipped`), and the tracker's label, link and close calls compare first. With either skip broken, `test_a_stopped_filing_reruns_once` and `test_a_stopped_retirement_reruns_once` stay green; with the record's `resumed` read broken, both fail. A test whose listing lags a write (GitHub's search index does) would prove the two skips; or they could go, if the fresh read is judged enough.
See .sdlc/work/558-register-on-github-issues/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-3] [idea] Count bug retirements on issues in retro once it reads issue history

Left undone by 558-register-on-github-issues, carried forward when it landed: Bug retirements on issues carry no `Sdlc-Retired:` trailer (no commit), so retro counts none until 2026-12-24-20 reads issue history: the spec left this open for the person.
See .sdlc/work/558-register-on-github-issues/notes.md in its commit.
Raised 2026-12-26.
