DECISION: READY

**Why:** R1–R8 are each built and tested by the reviewers' account. All four round-2 reviews pass, and the round-2 gate (`./check.sh`) is green with the tree unchanged. The one real bug from round 1 (a refusal-only citation hidden by copied output) and its three test gaps were fixed, and nothing suggests the spec was wrong.

**Open items:** none. No CHANGE is unresolved, and there is no `notes.md`, so there are no undone items to dispose of. `findings.md` records these nits as minor:
- `reviewer-behaviour.md:111` reads as if every refusal needs a rerun (docs).
- `reviewer-behaviour.md:112` is an over-long line (code, docs).
- The `evidence.py` docstring's copied-output sentence omits the refusal exception (docs).

**Decisions to confirm:** none. The change has no `decisions.md`.

**For the person at ship:**
- **What to read first:** `plugins/factory/scripts/evidence.py`, in particular `_refused()`, `_home_calls()` and the order in `evidence_problems()`. This change makes the evidence check pass a little more, and autopilot lands what `verdicts` passes.
- **One refinement of the spec's design:** the design said the copied-output rule was unchanged. A matching refusal now takes precedence over that skip, which R3 requires.
- **What was checked against real data:** the behaviour reviewer ran 313's actual round-3 reply and record, and got no problem. 2026-12-08-19's host record wasn't available, so that case rests on tests built from the refusal wording in the report.
- **Interface touched:** `MEND_CAUSE_NAMES` gains `refused` in `factory.py` and `scripts/factory_records.py`. It is named in the spec's *Contracts touched* and R7.

- IMPACT: patch — the factory no longer stops a change over a command that did run; nobody has to do anything differently.
