VERDICT: PASS

Both docs the diff touched, `docs/REFERENCE.md` (about line 620) and `plugins/factory/README.md` (about line 460), now state the new rule. The rule is that a block held under 2 seconds adds a history row only for an `accept` or `precheck` whose every check ran and gave an exit. I checked the diff against `intent.md`, and the wording matches. `AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md` make no claim about the 2-second floor.

## Notes
- NIT: docs/REFERENCE.md:620: "(so does a shorter `accept` or `precheck` whose every check ran and gave an exit)" leaves out that a check held as not read-only, skipped or timed out doesn't count. A reader could take "ran" to cover those. Adding "none skipped or timed out" would settle it. {docs S low}
- NIT: plugins/factory/README.md:462: the sentence is long and breaks mid-clause after "A step whose step and level have". Rewrapping it would help. {docs S low}
- Done well: both docs keep the rationale for the floor, which is that a command that never started mustn't pull a step's measure down. Both also name the exception narrowly.
- I read `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, `plugins/factory/README.md` and the diff of both edited docs. I read the first 60 lines of `intent.md`, which hold the whole spec for this Tier 1 change. I ran only greps on the docs.
- I didn't read the code diff in `machine_pool.py`, `factory.py` or `landing.py`, so I haven't checked that the docs match what the code does.
