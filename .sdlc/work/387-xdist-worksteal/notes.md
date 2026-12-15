# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## Timings

The two `-n auto` figures the intent's outcome asks for, both from 2026-12-15 on the same
10-core machine, as the intent records them:

| `--dist` | Wall time | Time inside tests | Efficiency | Passed |
|---|---|---|---|---|
| `load` (before) | 647 s | 5,133 s | 79% | 6,302 |
| `worksteal` (after) | 616 s | | 92% | 6,302 |

The builder did not rerun them: a builder session keeps to its share of the machine
(`SDLC_CPUS`, 1 in this session), and a `-n auto` run takes every core from the builds and gates
sharing it. Its one full run was `factory.py check 387`, `check.sh` with worksteal at a gate's
share while other work ran: 6,300 passed, 62 skipped, 2 failed (below), pytest's 682 s. That is
not comparable with the figures above, since its worker count and the machine's load differ.

- [x] Rerun the comparison on an idle machine, `uv run --group dev pytest -q -n auto --dist load` → seed: 2026-12-15-14
  then `... --dist worksteal`, and record both wall times here (the intent's open question on
  noise across runs, and the one on a gate's share, would want two or three runs each).

## A test that reads the session's Bash timeouts

`tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` (its `host0` and
`host2` cases) fails when the suite runs inside a factory builder session: the session has
`BASH_DEFAULT_TIMEOUT_MS=420000` and `BASH_MAX_TIMEOUT_MS=900000` set, and the test, which never
clears them, adds the wait on top (`720000`, `1200000`). It passes with both unset. Not an order
dependency, and not this change's: the test leaks the caller's environment whatever the
scheduler.

- [x] Clear both variables in that test (`monkeypatch.delenv(..., raising=False)`) before it sets → dropped: duplicate of the pre-existing item below, which files the same fix.
  its own, so the suite passes inside a builder session.

- [x] pre-existing: tests/test_machine.py: `test_a_sessions_bash_timeouts_make_room_for_the_wait` (`host0` and `host2` cases) fails when the caller's `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set; it should `monkeypatch.delenv(..., raising=False)` both first. → nit: 2026-12-15-15
