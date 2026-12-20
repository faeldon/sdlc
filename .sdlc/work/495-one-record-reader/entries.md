# 495-one-record-reader — entries

## [2026-12-20-40] [nit] Reword test docstrings that call a moved name "core's copy"

Left undone by 495-one-record-reader, filed as a nit when it landed: Some test docstrings still describe a moved name as "core's copy" of the factory's (for example in `tests/test_board.py` and `tests/test_gate_queue.py`'s module docstring). The tests are right; only their prose is stale. A sweep of those docstrings is its own small change.
See .sdlc/work/495-one-record-reader/notes.md in its commit.

Theme: docs
Paths: tests/test_board.py, tests/test_gate_queue.py, tests/test_modules.py
Cost: S
Value: low
Raised by: 495-one-record-reader

## [2026-12-20-41] [idea] Merge the `KEPT_APART` record-reader pairs, one change per pair

Left undone by 495-one-record-reader, carried forward when it landed: The nine `KEPT_APART` pairs are candidates to merge, each a change of its own, since merging one changes a reader's fields (spec Boundaries: asks first).
See .sdlc/work/495-one-record-reader/notes.md in its commit.
Raised 2026-12-20.
