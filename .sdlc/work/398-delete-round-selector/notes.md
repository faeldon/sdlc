# 398 — Notes

## A round's gate, before and after

Before, `./round-check.sh` at `Scope: round`, from the gate records in history:

| Change | Round gate |
|---|---|
| 388 | 602.3 s |
| 392 | 647.4 s |
| 396 | 415.0 s |

After: the whole gate on this change, from the builder's own `factory.py check 398` run on the
finished build: pytest 460.22 s (6,292 passed, 62 skipped, 2 failed; the two failures are
below, and pass outside a builder session). That is what every build round's gate costs once
this lands, `./check.sh` at full scope.

This change's own round gates are still recorded as `Scope: round` with `Command:
./round-check.sh`, since the base branch still names it, though each runs the whole gate:
`round-check.sh` now only `exec`s `./check.sh`.

## Later

- [x] Delete `round-check.sh`, in a change built after this one lands, once no base branch names → seed: 2026-12-16-8
  it in `[commands] round_check`.
- [x] `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` reads the → nit: 2026-12-16-9
  ambient `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`: its `host0` and `host2` cases fail
  when the suite runs inside a factory builder session, which sets both (420000, 900000). They
  pass with both unset. The test should `monkeypatch.delenv` both before setting its own.

- [x] pre-existing: tests/test_machine.py: the same test. It is not touched by this change. → dropped: it duplicates the previous item, which is filed as a nit.
