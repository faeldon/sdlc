VERDICT: PASS

- PREEXISTING: [context] docs/REFERENCE.md:1581: it calls every counted attempt in `build/land-accept.md` "a stop for the person". The train loop also records an attempt there when it runs `accept` itself on a stacked change (`RUN_STEPS` in `landing.py`), and that stops nobody. This change only leaves `precheck`'s attempts out of the count.

## Notes

- NIT: docs/FEATURES.md:54: `acceptance checks` is still "run by `sdlc.py accept` at ship and at a landing". The factory build's `precheck` now runs them too, as the entry below it says. {docs S low}
- NIT: plugins/factory/README.md:577: the "What it leaves in the change's folder" tree doesn't list `runs/ready-waits.jsonl`. REFERENCE.md *Metrics* does name it. {docs S low}
- NIT: plugins/factory/README.md:242: "`gate` and `accept` refuse to add to it" now applies to `precheck` too. {docs S low}

All four doc changes kept from round 1 were made, and so was the `docs/REFERENCE.md:934` nit about `precheck`.

Done well:
- The `accept_stops` sentence now matches `landing_accepts()`, which skips attempts marked `By: precheck`.
- The *Metrics* claim that the five `wait_*` fields add up to `ready_wait` now holds, because `lead_trailer()` rounds the running total.
- The board-card sentence covers the held case, where only the count shows.

What I read:
- `decisions.md`, my round-1 review and the builder's round-2 report.
- The uncommitted diff of `AGENTS.md`, `docs/`, the factory README and the build and land skills.
- The diff of `factory.py`, `landing.py`, `factory_records.py` and `metrics.py`.
- I used `grep` and `sed` on the factory README, `docs/FEATURES.md`, `docs/REFERENCE.md` and `landing.py` to check the nits and the loop's `accept` step.

I didn't reread `README.md` or `docs/CONTRIBUTING.md` in full this round, and I ran no tests or gate.
