VERDICT: PASS

The change does what the spec says, and I found nothing to fix in the rebase.

- **Mend-spent stop:** the `way` for a reply still unreadable after its one mend is now `reask` (a person-approved fresh session) or `hand` (ship by hand). It is never `rerun`.
- **Stops that keep their way:** `mend` while a mend is left, `parked`, `ship` after a commit and `rerun` are unchanged.
- **Edit stops:** the stop for an agent editing `decisions.md` or `spec.md` still falls under `rerun`, as `land-1.md` noted. That edit isn't a reply problem, so rerunning after the person restores the file is the right way. This matches the behaviour before the change.
- **Rebase merge in `run_state.py`:** the diff keeps `factory.edit_problems` ahead of the new `owed`, `left` and `spent` logic. HEAD's `done` and `every` mechanism is gone and nothing else used it.
- **Targeted tests:** the mend, reask, verdicts, edited and stopped tests across the agent, loop, land, train, board and decisions suites gave 100 passed and 2 skipped.
- **Gate:** I cited the round-2 gate record rather than rerunning it. It ends in "Validation passed".

## Notes
- This change has no `checks.md`, so there is no acceptance check to assess.
- The spec names no single end-to-end command. The closest path is the loop tests, `verdicts` and the reask and `hand` paths, and the targeted run above covers them.
- I did not run the whole suite; the gate record is the whole-suite result.

## Evidence
$ uv run --group dev pytest -q -n auto -k "mend or reask or verdicts or edited or stopped" tests/test_factory_agent.py tests/test_factory_loop.py tests/test_land.py tests/test_train.py tests/test_board.py tests/test_factory_decisions.py
$ git diff 71fc8c2af316f39d8b350728b9e24afb060b2a4b...HEAD -- plugins/factory/scripts/run_state.py
$ tail -5 .sdlc/work/264-mend-spent-way-on/build/round-2.gate.md
