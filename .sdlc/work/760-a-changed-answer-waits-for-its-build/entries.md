# 760-a-changed-answer-waits-for-its-build — entries

## [2026-12-31-26] [idea] Drop the dead `(supersedes D<n>)` parsing from `built_after_raise()` and `_built_after_raise()`

Left undone by 760-a-changed-answer-waits-for-its-build, carried forward when it landed: `built_after_raise()` (factory.py) and `_built_after_raise()` (run_records.py) now apply only to blocking lines, because a builder's changed default no longer clears on its own round's `BUILT` line (760) and a kept builder default never reached them. Their `(supersedes D<n>)` handling reads a default's raise, so it can no longer change an outcome. That parsing could be dropped from both copies in a change of its own.
See .sdlc/work/760-a-changed-answer-waits-for-its-build/notes.md in its commit.
Raised 2026-12-31.
