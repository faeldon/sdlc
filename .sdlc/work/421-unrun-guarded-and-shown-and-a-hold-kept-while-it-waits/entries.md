# 421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits — entries

Retire 2026-12-17-17: taken in by 421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits

## [2026-12-17-18] [nit] Unset SDLC_FACTORY_AGENT_SESSION in a fixture so the tell tests pass inside an agent session

Left undone by 421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits, filed as a nit when it landed: The `tell` tests in `tests/test_factory_edits.py` (378, 412) fail when the suite runs inside a factory agent's session, which has `SDLC_FACTORY_AGENT_SESSION` set, so `tell` refuses. They pass with it unset. A conftest fixture that unsets it for the tests would let a builder run them as they are.
See .sdlc/work/421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits/notes.md in its commit.

Theme: tests
Paths: tests/conftest.py, tests/test_factory_edits.py
Cost: S
Value: med
Raised by: 421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits
