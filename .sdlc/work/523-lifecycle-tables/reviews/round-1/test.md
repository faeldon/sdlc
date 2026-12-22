VERDICT: PASS

## Notes

**Requirement coverage.** Each requirement has a test or check that would fail without it. I judged this by reading the tests and the diff.

| Requirements | Proved by |
|---|---|
| R1, R2, R19 | `tests/test_lifecycles.py`: each way the sample table can be wrong, every `_LIFECYCLE` table, and each diagram compared with `docs/PROCESS.md` |
| R3–R6 | `tests/test_deploy_lifecycle.py`: real record and lock, the trail at each write, reader cells, the source scan, and `close` / `close --check` in every state, including unwritten ones |
| R7–R11 | `tests/test_train_lifecycle.py`: state from a real file and lock, both tables' moves, cells, scan, `begins`, and `builds` across all three commands |
| R12–R18 | `tests/test_stage_lifecycle.py`: names and order, each guard in every stage and following an added stage, the moves, the `stage` and `ship` refusals, and the three reader lists |
| R20 | `checks.md`, *the docs name each table* |
| R21 | `tests/test_modules.py`, unchanged |

**Well covered**
- The guard tests run the real command in every stage. `test_each_guard_lets_its_step_go_ahead_where_it_always_has` writes the allowed sets out by hand, so a table that changes can't silently change what the code does.
- R11 and R15 assert that a refusal leaves the files as they were. R16 also checks that git status is unchanged.
- The two edited tests (`test_factory_agent.py`, `test_factory_seed.py`) keep their assertions and now go through `build`.
- The spec's edge case of `deployed` clearing an unknown-state entry is covered by the older entries in `tests/test_deploy.py`.

**`checks.md`, *the docs name each table*** (not run). I expect it to pass on this build and to fail without the change, since the new heading and table names would be missing. It only reads files. It greps single tokens and one heading line, so a prose rewrap won't break it.

**Nits**
- NIT: tests/test_stage_lifecycle.py:423: the spec says every guard refuses a change with no readable `stage:`, but the guard loop (and `stage`'s refusal test at line 109) covers only declared stages; loop over `STATES` so `None` is run too, expecting a refusal {tests S med}
- NIT: tests/test_train_lifecycle.py:95: for the spec's edge case of a loop that removed the train but still holds its lock, only the state is asserted; also assert that `train --begin` still refuses there {tests S med}
- NIT: tests/test_lifecycles.py:13: if `tables()` found nothing, the two parametrized table tests would be skipped rather than fail; assert that `TABLES` holds the five names {tests S low}

**Test run.** I ran no tests, since no finding depends on one. `build/round-1.gate.md` records `GATE: PASS` for `./check.sh --round` (scope: round, exit 0, 408.4 s, tree unchanged). Its last 80 lines show only plugin validation, so it gives no test count. The builder's report says 7,901 passed for the whole suite; that is the builder's figure, not the gate's.
