VERDICT: PASS

## Notes

- NIT: docs/FEATURES.md:54: `acceptance checks` is still "run by `sdlc.py accept` at ship and at a landing", but the factory build's `precheck` now runs them too, as the entry below it says. {docs S low}
- NIT: plugins/factory/README.md:577: the "What it leaves in the change's folder" tree doesn't list `runs/ready-waits.jsonl`. REFERENCE.md *Metrics* does name it. {docs S low}
- NIT: plugins/factory/README.md:270: "`gate` and `accept` refuse to add to it" now applies to `precheck` too. {docs S low}
- NIT: docs/PROCESS.md:36: the factory build's `calls:` list doesn't include `precheck`. The list already left out several of the skill's commands before this change, such as `park` and `restart`. {docs S low}

**The landing round:** `build/land-1.md` says it resolved conflicts in `factory.py`'s `HELP_ORDER` and in `tests/test_modules.py`, neither of which is a doc. `conflicts.md` also records an earlier move that conflicted in `AGENTS.md`, `docs/REFERENCE.md`, the factory README and the build skill. In this diff their hunks add or reword only this change's points, and I found no conflict markers.

**Already filed:** REFERENCE.md's `accept_stops` text, which calls each counted attempt a stop for the person, is already a bug in this change's `entries.md` (2026-12-08-10). I haven't raised it again.

**Done well:** REFERENCE.md *Metrics* explains all five `wait_*` fields, where each comes from and which one wins an overlap. It also says that a `Close` commit without them is unsplit, not a wait of 0.

**What I read:**
- The diff from `c4dd1542` of `AGENTS.md`, `docs/FEATURES.md`, `docs/REFERENCE.md`, the factory README and both factory skills.
- `intent.md`, `spec.md`, `decisions.md`, `decision.md`, `build/land-1.md`, `conflicts.md`, and my round 5 and 6 reviews.
- Greps of the named docs and `docs/PROCESS.md` for `precheck`, `accept`, `ready_wait`, the train log and conflict markers.

I didn't read `plan.md`, and I didn't reread the unchanged parts of the docs from start to finish. The code diff was too large to show in full and I only saw its start, so I relied on the earlier rounds for it. I didn't run the gate or any tests.
