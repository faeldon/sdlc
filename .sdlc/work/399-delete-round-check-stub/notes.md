# Notes

- [x] `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait`'s `host={}` and → nit: 2026-12-16-11
  `BASH_DEFAULT_TIMEOUT_MS=x` cases don't `monkeypatch.delenv` `BASH_DEFAULT_TIMEOUT_MS` /
  `BASH_MAX_TIMEOUT_MS`, so run from inside a factory agent's session (which sets them to
  420000/900000) they read the session's values and fail (720000/1200000). They pass with both
  unset. Out of this change's scope; a one-line `delenv` for each in the test fixes it.
