VERDICT: PASS

## Notes

- **No new switch (`checks.md`):** I expect it to pass.
  - `REMOTE_PAIRS` holds exactly three `_remote"` entries.
  - `REMOTE_PAYS = 2` is present at line 7072.
  - The diff of `scripts/sdlc.py` and `defaults/` against the base is empty.
  - Nothing matches the forbidden `accept_remote`, `remote_factor`, `remote_threshold` or `remote_pays` assignments.
- **The docs say when a remote pays (`checks.md`):** I expect it to pass. I ran each of its greps by hand as a separate count, and every one returned at least 1. `docs/REFERENCE.md` has 3 matches for `first when it pays; exit 75`. The other phrases are in REFERENCE, the factory README, CONTRIBUTING, SDLC.md, `config.toml` and `tests/remote_gate.py`.
- **Landing conflicts:** `build/land-1.md` says two files were conflicted, `plugins/factory/README.md` and `tests/test_machine.py`, and that both were resolved by keeping both sides. I found nothing wrong with that in the diff. The gate record `land-1.gate.md` is PASS (exit 0, `./check.sh --remote`).
- I did not run the gate or the whole suite, as the instructions say.

## Evidence

- **Reading the diff:** I read the intent and `checks.md`, then diffed `e0e6250c...HEAD`. The diff changes `factory.py`, `machine_pool.py`, `tests/remote_gate.py`, three test files and the docs.
- **Named tests:** I ran `pytest -n 2 tests/test_remote_gate.py tests/test_factory_gate.py -k "pay or remote or weigh"`. All 121 passed. These tests cover the end-to-end path the spec describes, a remote run weighed against local history. The gate's own record covers the rest of the suite.
- **Acceptance greps:** I ran the greps from the two acceptance checks as counts, not the checks themselves. All came out as the checks expect.
- **Not run:** I did not run `check.sh --remote` or the real remote.
