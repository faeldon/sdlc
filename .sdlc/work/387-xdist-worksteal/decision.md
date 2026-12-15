DECISION: READY

**Why:** Every reviewer (code, test, docs, security, behaviour) passed round 1, and the round gate passed. The change matches the intent: `--dist worksteal` on the `check.sh`, `round-check.sh` and CI Linux pytest lines, the `pytest-xdist>=3.2` floor, and the pinned test lines. `checks.md` covers the CI line and the floor, and a revert would fail it. The wall-time rerun is a step for a person on an idle machine, not a stand-in for a test. The intent's own figures (647 s with `load`, 616 s with `worksteal`) are already in `notes.md`.

**Open items:** None. No CHANGE is unresolved in any reviewer's report.

**Decisions to confirm:**
- SETTLED: D1: The intent's Affected section names the retro.test_times command in .sdlc/config.toml as a file to change, and plan.md ("Files to change") applies it. The code reviewer's round-1 PASS endorses it. Only the scheduler changes, so each test's own time is barely affected.
- SETTLED: D2: This is the code reviewer's agreement with D1 and adds no separate choice. The same plan.md entry and the intent's Affected section settle it.
- D3 is a behaviour-round finding, not an open default. It records a pre-existing failure of tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait when the caller's BASH_*_TIMEOUT_MS variables are set. That failure doesn't depend on the scheduler, and notes.md carries its follow-up as an undone item (below). I treated it as covered there. The person can tick it at the landing.

**For the person at ship:**
- Look first at check.sh, round-check.sh and .github/workflows/check.yml, all sensitive paths. Each should differ only by `--dist worksteal`, and the Windows `-m portable` line should be untouched.
- Then check pyproject.toml and uv.lock (floor `>=3.2`, 3.8.0 still locked), and the retro.test_times line in .sdlc/config.toml.
- No published interface is touched. The intent's Contracts section says none.
- The timing rerun, `uv run --group dev pytest -q -n auto --dist load` then `--dist worksteal` on an idle 10-core machine, is the maintainer's step. It is not an agent's.

- IMPACT: none — the repo's own gate and CI run faster. Nothing a plugin user receives or does changes.

**Each undone item's disposition:**
- UNDONE: Rerun the comparison on an idle machine, `uv run --group dev pytest -q -n auto --dist load` then `... --dist worksteal`, and record both wall times here (the intent's open question on noise across runs, and the one on a gate's share, would want two or three runs each). → seed: Re-measure xdist load vs worksteal on an idle machine, with repeat runs and at a gate's share
- UNDONE: Clear both variables in that test (`monkeypatch.delenv(..., raising=False)`) before it sets its own, so the suite passes inside a builder session. → dropped: duplicate of the pre-existing item below, which files the same fix.
- UNDONE: pre-existing: tests/test_machine.py: `test_a_sessions_bash_timeouts_make_room_for_the_wait` (`host0` and `host2` cases) fails when the caller's `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set; it should `monkeypatch.delenv(..., raising=False)` both first. → nit: tests/test_machine.py: Clear BASH_*_TIMEOUT_MS in the bash-timeouts test {tests S med}
