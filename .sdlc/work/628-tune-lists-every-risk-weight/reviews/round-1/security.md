I found nothing exploitable, so the verdict below is PASS.

VERDICT: PASS

## Notes

**Trust boundaries.** The only untrusted input here is `[autopilot.risk_weights]` in a host's `.sdlc/factory.toml`. `autopilot_config()` still reads it from the base branch's copy (`factory._base_factory(root)`), so a change in flight can't loosen the run it's in (R28). The change adds no input, command, subprocess, path, network call or dependency. It also writes nothing: `tune` only reads, and `tune --commit` is unchanged (616).

**What the change does, checked against STRIDE:**
- **Tampering / Elevation:** the set of keys `_weights()` accepts stays the same. Before, it was `SIGNAL_KINDS ∪ RISK_FACTORS`; now it is `set(risk_defaults())`, which is `SIGNAL_KINDS ∪ RISK_WEIGHTS ∪ RISK_FACTORS`. Every `RISK_WEIGHTS` key (`sensitive`, `impact`, `escalated`, `resolved`, `unbuilt`, `unreviewed`, `issue`) is already in `landing.SIGNAL_KINDS`, so no new key is accepted. The defaults are built in the same order with the same override order, so no default changes. `RETIRED_RISK` keys are still removed and warned about before `_weights()` runs.
- **Repudiation / review:** every newly listed `autopilot.risk_weights.*` key matches the `autopilot.risk_weights.*` pattern in `LIGHTENS_REVIEW`, so `guards_review: true` holds. The new test asserts this for every risk row. The change shows more keys that can lighten a review; it hides none.
- **Denial of service:** in `tuning._settings()`, `auto["risk_weights"][k]` is indexed over `risk_defaults()`. `autopilot_config()` builds `auto["risk_weights"]` from that same dict, so every key exists and there is no `KeyError` path.
- **Information disclosure:** `tune` prints a few more config values that it already reads. These are numeric weights, not secrets.

**Low (outside this diff, for awareness only):** `_weights()` (`autopilot.py:235`) accepts any int or float as a weight. That includes `0`, negative numbers and TOML's `nan` and `inf`. A weight like that could lower a risk score below autopilot's bound. Only the base branch's `factory.toml` can set it, and `tune` marks every such key `guards_review`, so it isn't exploitable from a change. Rejecting weights that aren't positive and finite would be cheap hardening if someone wants it later.

**Done well:** one source, `risk_defaults()`, feeds both `autopilot_config()` and `tune`. That removes the second, shorter copy of the risk keys, which was the drift this change exists to fix. The test also builds its expectation from the constants independently, so a mistake in `risk_defaults()` itself would show up.

**What I checked and ran:**
- Read `intent.md`, `decisions.md` (D1 is about the gate's budget, not security), the full diff and `build/round-1.gate.md` (PASS, `Scope: round`).
- Read the `RISK_WEIGHTS`, `RISK_FACTORS`, `RETIRED_RISK` and `SIGNAL_KINDS` constants, `_weights()` and `LIGHTENS_REVIEW`.
- Ran `pytest tests/test_factory_tune.py -k "risk_weight or every_key_once"` in the foreground: 2 passed.
