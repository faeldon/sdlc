VERDICT: PASS

The short questions behave as the spec says. The build and land skills' wording and the README and AGENTS.md text are in place. I found no CHANGE, DECISION or FINDING.

## Notes
- **Gate:** the round-1 gate record (`build/round-1.gate.md`) is PASS with `Scope: round`. I did not run the gate or the whole suite.
- **End-to-end path:** the spec's path is `start --for build` and `land-check` emitting `question`, `details` and `typed`. I ran the question, details, short-form and shown tests across `tests/test_factory_depth.py`, `tests/test_factory_seed.py`, `tests/test_holding.py`, `tests/test_patch_round.py`, `tests/test_land.py` and `tests/test_metrics.py`. All 85 selected tests passed. They cover R1–R7.
- **checks.md, "show the details in the build and land WAITs":** I expect it to pass. I read the text it looks for, and the build and land `SKILL.md` files both contain each phrase and the `> \`Approve, on the full terms show the details prints? (yes` line.
- **checks.md, "the shape is documented":** I expect it to pass. The factory README has all three phrases and AGENTS.md has the invariant sentence.
- **Not run:** I did not run either check's `sh` block, as the rules require.

## Evidence
```
$ uv run --group dev pytest -q -n 2 tests/test_factory_depth.py tests/test_factory_seed.py tests/test_holding.py tests/test_patch_round.py tests/test_land.py tests/test_metrics.py -k "question or details or short or shown"
```
