VERDICT: PASS

## Notes
- Nothing in the four named docs is now false. None of them describes the light-round exhaustion rule, and REFERENCE.md's "a run never lightens" line (1538–1540) is about depth recording, which this diff doesn't change.
- The diff already updates the doc that owns the rule: `plugins/factory/README.md` (around lines 342–351), which gives the docs-only round, the `[light] rounds < rounds` condition, the exhaust cases and the `max_runs` count. Build's `SKILL.md` question template carries the same clause.
- NIT: plugins/factory/README.md:342–351: the added passage is dense, and a short list of the three outcomes (docs round, exhaust, turns full) would read faster. {docs S low}
- Done well: the README states the precise trigger. It limits the round to docs paths read from the base branch's `[docs]`, and says the round stays light unless it strays past the docs.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md, via greps for light, rounds and exhaust. I also read the diffs of the factory README, `rework.md` and build's `SKILL.md`. I did not read the `factory.py` or `run_state.py` code diffs.
