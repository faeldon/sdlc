# 373-round-gate-narrows — entries

Retire 2026-12-10-9: taken in by 373-round-gate-narrows

## [2026-12-14-26] [nit] Read only a gate tail's failing-test lines into the round corpus

Left undone by 373-round-gate-narrows, filed as a nit when it landed: `FAILING_RE` in `.sdlc/round-corpus.py` takes every `tests/test_*.py` a failed tail names, so a path in an assertion's message (349's `test_land.py`, a parameter of `test_windows.py`) is a case too; reading only `FAILED tests/...` and `tests/...:<line>:` lines would be exact.
See .sdlc/work/373-round-gate-narrows/notes.md in its commit.

Theme: robustness
Paths: .sdlc/round-corpus.py, .sdlc/round-corpus.json
Cost: S
Value: low
Raised by: 373-round-gate-narrows
