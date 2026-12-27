VERDICT: PASS

The change does what the intent says. No `checks.md` exists, so there were no acceptance checks to read.

## Notes
- The intent is Tier 1 and names no end-to-end command beyond `factory.py tune`, so I ran that.
- I ran only `tests/test_factory_tune.py`, never the whole suite. The gate record `build/round-1.gate.md` shows PASS for the round check.
- I ran no `checks.md` command and nothing in the background.

## Evidence
- **Code:** `autopilot.risk_defaults()` is now the one source of the risk keys and defaults. It puts every `SIGNAL_KINDS` kind at `RISK_OTHER` first, then `RISK_WEIGHTS`, then `RISK_FACTORS`. `autopilot_config()` and `tuning._settings()` both read it. The retired keys are filtered out before the weights are built and are not in the dict. The README line now says `tune` lists every kind it weighs.
- **`tune` run:** `factory.py tune` prints 28 `autopilot.risk_weights.*` rows. That fits 26 signal kinds plus the two factors, `pushed` and `stacked`. The rows I looked at show the right values:
  - `deploy`: value 1, default 1, set false.
  - `pushed`: 2.0.
  - `stacked`: 1.5.
  - `sensitive`: 3.
  - Every row has `guards_review: true`.
- **Tests:** the 19 tests in `test_factory_tune.py` pass. They include the new `test_tune_lists_every_risk_weight_autopilot_reads`, which checks:
  - the keys are listed once each, and match the signal kinds plus the factors;
  - the defaults match what `autopilot_config()` resolves for an empty table;
  - no retired key is listed;
  - a host's `deploy = 4` and `stacked = 2.5` show as set;
  - every listed key has `guards_review: true`.
