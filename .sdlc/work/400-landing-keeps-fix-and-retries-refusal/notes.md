# Notes

- [x] `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` reads the → nit: 2026-12-16-14
  runner's own `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`: run from a Claude Code session
  that sets them, its `{}` and `x` cases fail. It should `monkeypatch.delenv` both before setting
  the host's. Not this change's.
