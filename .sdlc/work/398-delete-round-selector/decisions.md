# Decisions

- [x] D1 (builder round 1, finding): `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` fails its `host0` and `host2` cases when the suite runs inside a factory builder session, which sets `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`. Any builder's full `factory.py check` run will be red until the test clears both variables. It passes with them unset. → decided: seen
- [x] D2 (approver round 1, look): `tests/test_machine.py: test_a_sessions_bash_timeouts_make_room_for_the_wait` — it is D1 above. The person can acknowledge it and answer D1 in `/sdlc-factory:decide`. → decided: seen
