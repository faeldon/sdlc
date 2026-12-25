# Decisions

- [x] D1 (behaviour round 1, finding): `command_kind()` calls `pytest -k foo` and a `cd x && pytest -q` chain "suite", which is conservative. The intent's open question raised `-k`, and the plan should name it if the builder meant it. → decided: seen at landing
- [x] D2 (behaviour round 2, finding): `pytest tests` (a bare directory with no `/`) is sized `suite`, and so is `pytest tests/a.py -n auto`. The first errs to the conservative side, as the spec says to. It only costs a larger reservation for a rare shape, so I raise no CHANGE. → decided: seen at landing
