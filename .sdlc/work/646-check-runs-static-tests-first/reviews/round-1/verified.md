- KEPT: test: C1: tests/test_static_gate.py: `_keep_static` raises on `missing()` and `offenders()` (conftest.py lines 188–192). Both existing tests call the `static_gate` helpers directly with stand-in items. Deleting those calls from conftest.py would leave them passing, and no test runs the wiring end to end. This is a missing guard test.

## Notes
I read `tests/conftest.py`, `tests/test_static_gate.py` and `git status`. I ran nothing. Both tests that call the helpers directly are as C1 describes. Whoever writes the end-to-end tests needs the planted plugin to set `static_gate.STATIC` before collection.
