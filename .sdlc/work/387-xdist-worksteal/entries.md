# 387-xdist-worksteal — entries

## [2026-12-15-14] [idea] Re-measure xdist load vs worksteal on an idle machine, with repeat runs and at a gate's share

Left undone by 387-xdist-worksteal, carried forward when it landed: Rerun the comparison on an idle machine, `uv run --group dev pytest -q -n auto --dist load` then `... --dist worksteal`, and record both wall times here (the intent's open question on noise across runs, and the one on a gate's share, would want two or three runs each).
See .sdlc/work/387-xdist-worksteal/notes.md in its commit.
Raised 2026-12-15.

## [2026-12-15-15] [nit] Clear BASH_*_TIMEOUT_MS in the bash-timeouts test

Left undone by 387-xdist-worksteal, filed as a nit when it landed: pre-existing: tests/test_machine.py: `test_a_sessions_bash_timeouts_make_room_for_the_wait` (`host0` and `host2` cases) fails when the caller's `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set; it should `monkeypatch.delenv(..., raising=False)` both first.
See .sdlc/work/387-xdist-worksteal/notes.md in its commit.

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 387-xdist-worksteal
