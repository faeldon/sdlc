VERDICT: PASS

The spec's path is the review round's verdict reading, which the new `tests/test_unrun.py` covers end to end. All 19 of its tests pass. Both of the change's checks should pass.

## Notes
- **Gate:** the gate record for round 1 (`build/round-1.gate.md`) says PASS, with `./check.sh` exiting 0. I did not run the gate again.
- **Check 1, "Reviewer briefs say what to do when no command runs":** I expect it to pass. All seven `reviewer-*.md` briefs contain `UNRUN:`, which I confirmed with a count, not by running the check.
- **Check 2, "The docs name runs/unrun":** I expect it to pass. `AGENTS.md`, `run_state.py` and the factory README each contain `runs/unrun`, which I confirmed with a count, not by running the check.
- **Not run:** the other new tests, in `test_machine`, `test_land`, `test_factory_agent`, `test_factory_loop` and `test_prompts`, are covered by the gate record. I did not rerun them.

## Evidence
```
$ uv run --group dev pytest tests/test_unrun.py -q -n 2
$ grep -c 'UNRUN:' plugins/factory/agents/reviewer-*.md
$ grep -c 'runs/unrun' AGENTS.md plugins/factory/scripts/run_state.py plugins/factory/README.md
```
