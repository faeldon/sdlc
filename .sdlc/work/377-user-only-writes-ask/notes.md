# Notes

- [x] `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` (`host0`, → dropped: the same fault as the `pre-existing:` item for tests/test_machine.py:2402, which is filed as a nit
  `host2`) fails when run from a session that sets `BASH_DEFAULT_TIMEOUT_MS`/`BASH_MAX_TIMEOUT_MS`
  (a factory builder's session does): the test never clears the inherited values. It passes with
  them unset. Not this change's; a `monkeypatch.delenv` for both, before the case's own, fixes it.
- [x] Spec Verification 6 (the delay one `uv run` of `guard.py` adds to a plain `ls`) is the → dropped: it is one of your live checks at the landing, not follow-up work
  person's live check; write its figure here when it's measured.

- [x] pre-existing: scripts/metrics.py:292: `COMMAND_RE` only matches an entry that starts with `<command-name>`. A non-`sdlc` command written `<command-message>` first is therefore not counted as a command, and its tags may be counted as the person's words. → nit: 2026-12-15-1
- [x] pre-existing: tests/test_machine.py:2402: `test_a_sessions_bash_timeouts_make_room_for_the_wait` doesn't clear inherited `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS`, so it fails in a builder session (from `notes.md`; I didn't rerun it). → nit: 2026-12-15-2
