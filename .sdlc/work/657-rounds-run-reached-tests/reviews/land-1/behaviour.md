VERDICT: PASS

## Notes

All checks in `checks.md` are read, not run.

- **Nothing builds the map and nothing is added:** I expect it to pass.
  - `check.sh` and `gate.yml`, comments stripped, name `impact_map` 0 times.
  - `conftest.py` and `remote_gate.py` have 0 imports or path references to `impact_map`.
  - The diff touches none of `gate.yml`, `pyproject.toml` or `uv.lock`.
  - `impact_gate.py` imports only `__future__`, `datetime`, `json`, `os`, `re`, `subprocess`, `pathlib` and `static_gate`, all in the allowed list.
- **The docs name the map:** I expect it to pass.
  - `check.sh`, `round_gate.py`, `remote_gate.py` and `config.toml` each have at least one match for `impact_map.py build` or `impact-map.json`.
  - The two `CONTRIBUTING.md` sentences are there. The first is at line 156 ("a round leaves out more (657): after the `TRIGGERS` leave-out…") and the second at line 228 ("A round whose impact map narrows it here (657, *The gate* above: `impact-map.json`, rebuilt by `tests/impact_map.py build`"). Both follow the checked wording as far as I read them, and I did not run the multi-line regex.
- **Not run:**
  - I built no real map and ran no real remote round, because the spec leaves both to the person (its Verification section).
  - No map exists in the git common dir, so a local `--round` here is today's.

## Evidence

- **Gate record:** I read `build/round-1.gate.md`. It shows `GATE: PASS`, attempt 1, `Scope: round`, `./check.sh --round --remote`, exit 0. I did not rerun the gate.
- **End-to-end tests:** I ran `tests/test_impact_gate.py`, with 2 workers (`SDLC_CPUS=2`). All 42 passed. They cover the spec's behaviours on fixture maps:
  - narrowing by the map;
  - the always-kept tests;
  - the cases where nothing narrows;
  - every other mode selecting as today;
  - a test's child seeing no map;
  - a round narrowed to nothing passing;
  - the builder's assembly and a red build writing nothing;
  - the import-time reads and the whole-repo flag;
  - no `land_rest` while rounds narrow.
- **Not rerun here:** the remote-side tests, in `test_remote_gate.py`. I did not run them separately. The gate record covers them.
- **`checks.md` greps:** I ran the greps those two sections rest on, read-only. All gave the counts above.
