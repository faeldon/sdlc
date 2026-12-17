VERDICT: PASS

## Notes
- The spec names no person-run command beyond its targeted tests, so I ran those as the end-to-end path. The change is internal to the factory's review loop. 146 tests passed. They cover the changes-verdict, unrun, mend-cause and stop-way tests, plus `tests/test_modules.py`'s pins.
- Check `## Reviewer briefs say what to do when no command runs`: I expect it to pass. Each of the seven briefs contains `UNRUN:` (I counted 1 match in each).
- Check `## The docs name runs/unrun`: I expect it to pass. `AGENTS.md`, `run_state.py` and the factory README each contain `runs/unrun`.
- I didn't run `checks.md` or the full gate. The gate record (`build/round-1.gate.md`) is green, with exit 0 for `./check.sh`.
- This round's D3 asked for a rerun once slots were free. The targeted commands ran this time with no exit 75.

## Evidence
```
$ SDLC_CPUS=${SDLC_CPUS:-2}; uv run --group dev pytest -q -n "$SDLC_CPUS" tests/test_factory_loop.py tests/test_modules.py -k "changes_verdict or unrun or mend_cause or modules or stop_names" 2>&1 | tail -15
$ for r in code security test behaviour ui ux docs; do grep -c 'UNRUN:' plugins/factory/agents/reviewer-$r.md; done; grep -c 'runs/unrun' AGENTS.md plugins/factory/scripts/run_state.py plugins/factory/README.md
```
