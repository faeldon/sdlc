# Decisions

- [ ] D1 (builder round 1, finding): `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` fails when run inside a factory agent's session, because it inherits the session's `BASH_DEFAULT_TIMEOUT_MS`/`BASH_MAX_TIMEOUT_MS`. Any builder that runs `factory.py check` will see 2 failures that aren't its own.
