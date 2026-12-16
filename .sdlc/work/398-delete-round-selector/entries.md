# 398-delete-round-selector — entries

Retire 2026-12-14-26: taken in by 398-delete-round-selector

## [2026-12-16-8] [idea] Delete the round-check.sh stand-in

Left undone by 398-delete-round-selector, carried forward when it landed: Delete `round-check.sh`, in a change built after this one lands, once no base branch names it in `[commands] round_check`.
See .sdlc/work/398-delete-round-selector/notes.md in its commit.
Raised 2026-12-16.

## [2026-12-16-9] [nit] Clear BASH_*_TIMEOUT_MS in the bash-timeouts test

Left undone by 398-delete-round-selector, filed as a nit when it landed: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` reads the ambient `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`: its `host0` and `host2` cases fail when the suite runs inside a factory builder session, which sets both (420000, 900000). They pass with both unset. The test should `monkeypatch.delenv` both before setting its own.
See .sdlc/work/398-delete-round-selector/notes.md in its commit.

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 398-delete-round-selector

## [2026-12-16-10] [nit] `test_a_sessions_bash_timeouts_make_room_for_the_wait` reads the ambient `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`, so its `host0` and `host2` cases fail inside a builder session.

Raised by the test review of 398-delete-round-selector, round 1: tests/test_machine.py: `test_a_sessions_bash_timeouts_make_room_for_the_wait` reads the ambient `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`, so its `host0` and `host2` cases fail inside a builder session. It should `monkeypatch.delenv` both first. `notes.md` already records this.

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 398-delete-round-selector (correctness)
