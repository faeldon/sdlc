# 402-evidence-reads-escapes-and-hook-refusals — entries

## [2026-12-17-1] [nit] test_a_sessions_bash_timeouts_make_room_for_the_wait should delenv both timeout vars before setting host's

Left undone by 402-evidence-reads-escapes-and-hook-refusals, filed as a nit when it landed: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` reads the running session's `BASH_DEFAULT_TIMEOUT_MS`/`BASH_MAX_TIMEOUT_MS` (a factory agent's session sets both), so its `{}` and `x` cases fail when the suite runs inside such a session; it should `monkeypatch.delenv` both before setting `host`'s. Passes with them unset.
See .sdlc/work/402-evidence-reads-escapes-and-hook-refusals/notes.md in its commit.

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 402-evidence-reads-escapes-and-hook-refusals
