# Notes

- [x] `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` reads the → nit: 2026-12-17-1
  running session's `BASH_DEFAULT_TIMEOUT_MS`/`BASH_MAX_TIMEOUT_MS` (a factory agent's session
  sets both), so its `{}` and `x` cases fail when the suite runs inside such a session; it should
  `monkeypatch.delenv` both before setting `host`'s. Passes with them unset.
