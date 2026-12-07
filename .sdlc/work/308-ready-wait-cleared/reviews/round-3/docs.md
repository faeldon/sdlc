VERDICT: CHANGES

- CHANGE: [context] plugins/factory/README.md:177: the list of risk signals that keep a batch from approving itself still names "acceptance checks" with no qualifier. Since D3, `land_signals()` counts only checks not `passed` on the build as it stands, so a batch whose checks all passed can approve itself. Edit "acceptance checks" to "acceptance checks not already passed on the build as it stands". The land skill's signal list already says this.

## Notes

- NIT: docs/FEATURES.md:54: `acceptance checks` is still "run by `sdlc.py accept` at ship and at a landing". The factory build's `precheck` now runs them too, as the entry below it says. {docs S low}
- NIT: plugins/factory/README.md:577: the "What it leaves in the change's folder" tree doesn't list `runs/ready-waits.jsonl`. REFERENCE.md *Metrics* does name it. {docs S low}
- NIT: plugins/factory/README.md:242: "`gate` and `accept` refuse to add to it" now applies to `precheck` too. {docs S low}

Done well:
- D3 is stated consistently in `AGENTS.md`, REFERENCE.md's acceptance-checks paragraph, the factory README's script section (around line 919) and the land skill's signal list. The one miss is the README's earlier list above.
- REFERENCE.md says the train still runs passed checks again as stacked, so a reader doesn't take "no signal" to mean "never run again".

What I read:
- `intent.md`, `spec.md`, `decisions.md`, `decision-1.md`, the round 3 builder report and my round 2 review.
- The uncommitted diff of `AGENTS.md`, `docs/`, the factory README, the build and land skills, `factory.py`, `landing.py` and `factory_records.py`.
- I used `grep` and `sed` over the named docs, the factory README and skills, and `guide/` for other statements about acceptance checks and risk signals.

I didn't read `plan.md`, or reread `README.md` or `docs/CONTRIBUTING.md` in full. I ran no tests or gate.
