VERDICT: PASS

I found nothing that fails. Both scripts load the shared `run_records.py` and run. The module tests pass. All four checks in `checks.md` should pass.

## Notes
- The gate record `build/land-2.gate.md` says `GATE: PASS`. I read it and did not rerun the gate.
- **Check "The old name is gone":** I expect it to pass. The grep for `factory_records` found nothing, so the `!` holds.
- **Check "The copy pins are gone":** I expect it to pass. None of the six pin-test names is left in `tests`.
- **Check "The docstrings name the one reader":** I expect it to pass. `sdlc_path` is in `scripts/run_records.py`, and `run_records` is in `factory.py`. No factory script says the module keeps a copy.
- **Check "The map names the one reader":** I expect it to pass. All three docs name `run_records.py`, and `AGENTS.md` mentions `sdlc_path` 3 times, which is at least 2.
- The spec names no single end-to-end command for this refactor. I ran the closest paths: `factory.py --help`, `sdlc.py status`, and `tests/test_modules.py` (181 passed). That file holds the shared-name pin that replaced the six removed copy-pin tests.

## Evidence
```
$ uv run --group dev pytest tests/test_modules.py -q -n 2
$ uv run --quiet --script plugins/factory/scripts/factory.py --help 2>&1 | head -8; uv run --quiet --script scripts/sdlc.py status 2>&1 | head -8
```
