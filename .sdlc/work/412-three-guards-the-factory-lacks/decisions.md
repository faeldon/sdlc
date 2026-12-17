# Decisions

- [x] D1 (builder round 1, finding): The `tell` tests (the 378 tests in `tests/test_factory_edits.py`) fail when run from inside a builder session, because `SDLC_FACTORY_AGENT_SESSION` is set there and `tell` refuses. I ran every test with `env -u SDLC_FACTORY_AGENT_SESSION` for that reason. Any builder that runs those tests will see 7 failures that have nothing to do with its change. The gate, which runs outside a session, isn't affected. → decided: seen
