VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:3019: "at the landing's Step 3" describes `accept_stops` by where a person runs the check. If the landing skill's Step 3 was renumbered or reworded, the pointer may be stale. I didn't read the new `SKILL.md` step numbering to settle it. {docs S low}
- Done well:
  - The "Writes before a WAIT" count in AGENTS.md went from eleven to ten, with the `cases` entry removed. Both mentions of the count (that list and the "outside the ten above" line) changed together. The remaining list still counts to ten.
  - `cmd_cases()`'s docstring no longer claims it writes before the WAIT.
  - CONTRIBUTING and the factory README now agree that cases run after the yes, and that a failed case leaves its change out of the train.
- Docs read: AGENTS.md, docs/CONTRIBUTING.md, plugins/factory/README.md and the `factory.py` docstring diff. I also checked README.md and docs/REFERENCE.md by grep for lines that still say cases or acceptance checks run before the question, and found none. I read the intent but not spec.md or plan.md. I did not run any commands to check what the docs claim.
