- KEPT: code: C1: plugins/factory/scripts/factory.py:9267: a redirect is read as a test path, so a whole-suite run is sized `small`. I ran `command_kind` on `pytest > out.txt` and `pytest 2>&1 | tail`, and both gave `small`. The fix is to skip redirect words and their targets.
- KEPT: code: C2: plugins/factory/scripts/factory.py:9235: `PYTEST_VALUED` leaves out options that take a value, so the value reads as a test path. `pytest -q --cov src` and `pytest --junitxml r.xml` both gave `small`. Treating a non-dash word as a path only when it looks like one (`/`, `.py`, `::`, or it exists) is safer than listing options.

## Notes
- I ran `command_kind` from the worktree on five commands. `pytest > out.txt`, `pytest 2>&1 | tail`, `pytest -q --cov src` and `pytest --junitxml r.xml` each gave `small`, so each is a whole-suite run sized wrong. `pytest tests/x.py` gave `small`, which is correct.
- The C1 text was cut off before its examples. I confirmed the redirect case with my own `command_kind` runs.
- I did not read the gate record or run any test.
