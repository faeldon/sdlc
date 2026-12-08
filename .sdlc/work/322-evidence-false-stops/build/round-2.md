All four kept changes are addressed. The one real bug is fixed: a citation whose every run was refused no longer passes silently when some other call printed its `$ ` line. It now stops as `CITED_REFUSED`. The three files touched this round pass (329 tests), and lint and format are clean. I didn't rerun the full suite; the gate will.

## Kept changes

- **KEPT code: refusal-only citation hidden by copied output (R3).** The test came first: another call prints `$ {PYTEST}`, `./check.sh` runs green, and `PYTEST`'s only run is refused. It failed with no problem raised, as the reviewer said. In `evidence_problems()` I now look up `_refused_why()` first, whenever the citation has no whole or part run. The copied-output skip applies only when no refusal matches; otherwise the citation is counted and stops as `CITED_REFUSED`. The test now passes.
- **KEPT test: a move only home brings the session back (R6).** Added a worktree case: a trip to `/opt/scratch/host` with no reset line, then `cd <tree> && ls`, then bare `PYTEST`, cited as `cd <path-to-clone> && PYTEST`. It expects no problem.
- **KEPT test: refused calls are skipped in the home walk (R6).** Added two cases:
  - a green `PYTEST`, then a refused `PYTEST` and a refused trip, expects no problem;
  - a refused trip, then a green bare `PYTEST`, expects no problem.
- **KEPT test: R3 for a citation led by `cd` home.** Added a case where the only run of `PYTEST` was refused and the citation is `cd <path-to-clone> && PYTEST`. It expects `CITED_REFUSED` and not `CITED_NEVER_RAN`.

The three test-only cases passed before any code change, since they guard behaviour the code already had. To show they do guard it, I applied each mutant the reviewer named to `evidence.py`, ran the tests, and restored the file each time:

| Mutant | Result |
|---|---|
| A move home never brings the session back | 1 failed |
| `recorded` passed to `_home_calls()` instead of `calls` | 1 failed |
| The `rest` lookup removed from `_refused_why()` | 1 failed |

## Named runs

- `tests/test_evidence_record.py`: 53 passed.
- `tests/test_evidence_record.py`, `tests/test_factory_agent.py` and `tests/test_modules.py` together: 329 passed.

`plan.md` is unchanged, since the fix keeps its design. Nothing was added to `notes.md`, and no decisions were raised.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py
$ uv run --group dev ruff format --check . && uv run --group dev ruff check .
$ uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py
