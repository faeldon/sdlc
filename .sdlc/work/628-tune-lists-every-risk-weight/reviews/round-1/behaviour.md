VERDICT: PASS

## Notes
- This is a Tier 1 change, so there is no `spec.md` and no `checks.md`. I read the intent's Approach instead.
- I did not run the gate. `build/round-1.gate.md` records it as PASS (`Scope: round`).

## Evidence
- I ran `factory.py tune` in the worktree and parsed its `keys`.
  - It lists 28 `autopilot.risk_weights.*` keys, each once.
  - Signal kinds such as `deploy` now appear, and the list ends with the `pushed` and `stacked` factors.
  - The list starts with the five `RISK_WEIGHTS` keys: `sensitive` (value 3, default 3, `set` false), `irreversible` and `issue`, then the other kinds at the default weight.
  - Every one of them has `guards_review: true`.
- I read the diff.
  - `autopilot.risk_defaults()` returns every signal kind at `RISK_OTHER`, then `RISK_WEIGHTS`, then `RISK_FACTORS`.
  - `autopilot_config()` and `tuning._settings()` both read it, so the shorter second copy in `tuning.py` is gone.
  - `autopilot_config()` still removes `RETIRED_RISK` keys and warns about them, so they aren't listed.
- `pytest tests/test_factory_tune.py` ran 19 tests and all passed.
