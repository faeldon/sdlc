VERDICT: PASS

I ran the change's three test files and read the `checks.md` sections. I did not run the real map build or a narrowed round, because both need a real map and the build costs about 1.3 times a full suite. The 245 tests passed, and a no-map `--round` collected exactly what it did before the change.

## Notes
- **`Nothing builds the map and nothing is added`:** I expect it to pass. Run by hand, the greps found no `impact_map` in `check.sh` or `gate.yml`, and none in the `conftest.py`/`remote_gate.py` import patterns. `gate.yml`, `pyproject.toml` and `uv.lock` have no diff against the base. The import filter on `tests/impact_gate.py` printed nothing, so it imports only the standard library, `static_gate` and `pathlib`.
- **`The docs name the map`:** I expect it to pass. `check.sh`, `tests/round_gate.py`, `tests/remote_gate.py` and `.sdlc/config.toml` each match `impact_map.py build` or `impact-map.json`. Both multi-line `CONTRIBUTING.md` greps matched (exit 0).
- **Not run:** the real map build and a real narrowed round (spec Verification). No `impact-map.json` exists in the git common dir.
- **Not run:** a remote round against the mirror, which spends runner minutes and is the person's call.

## Evidence
- **Gate record:** `build/round-1.gate.md` shows `GATE: PASS` for `./check.sh --round --remote` (exit 0, scope round). I did not run the gate myself.
- **Named tests:** `uv run --group dev pytest -q -n $SDLC_CPUS tests/test_impact_gate.py tests/test_remote_gate.py tests/test_round_gate.py` gave 245 passed in 87 seconds. They cover the nothing-narrows cases, the other modes, the no-map fixture, the narrowed-to-nothing pass, the builder from stand-ins, the carry and shard selection, and the `land_rest` guard.
- **End-to-end fallback:** `SDLC_CHANGED=README.md SDLC_FORK=<merge-base> pytest --round --collect-only` collected 10107 of 11218 tests (1111 deselected). With no map present, this is the pre-change `TRIGGERS` leave-out (R3).
- **Builder entry point:** `tests/impact_map.py --help` prints `usage: impact_map.py build`, matching the spec's R7 command.
