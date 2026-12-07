DECISION: READY

**Why**
All three round 1 reviewers pass in round 2, the three changes the arbiter kept are made, and the round 2 gate (`./check.sh`) is green. The reviewers found the code unchanged apart from comments and a docstring, and the only new wording is in `docs/CONTRIBUTING.md` and the factory's build and land skills, as intended. The two items left in `notes.md` are minor and outside the nits this change took in.

**Open items**
- None. No CHANGE is unresolved.

**Decisions to confirm**
- SETTLED: D1: the intent's Approach asks for the sentence "where `cases` and `accept` run", and they run in `plugins/factory/skills/land/SKILL.md` (lines 104–111 and 172–178), not in the build skill. `plan.md` and `notes.md` record this, and both round 2 behaviour and docs reviews accept it.

**For the person at ship**
- Look first at the four new `run_in_background` sentences: `gate` and `open-seed` in `plugins/factory/skills/build/SKILL.md`, and `cases` and `accept` in `plugins/factory/skills/land/SKILL.md`. `open-seed` was added in round 2 under the Outcome's "every other script step that can take minutes".
- Then look at the new sentence in `docs/CONTRIBUTING.md` and the new comments in `scripts/sdlc.py`. One of those comments was wrong in round 1 and is now corrected.
- The two test files are mostly `ruff format` churn. Six `# fmt: skip` pragmas stay, three in each file, with reasons in `notes.md`.
- The intent has `depends_on: [293]`, and `runs/held.md` records a hold on 293.

**Release impact**
- IMPACT: patch — a factory supervisor is now told to run its slow steps in the background; the rest is docs, comments and test formatting.

**Undone items**
- UNDONE: Rewrap the remaining prose lines past 100 columns in `docs/REFERENCE.md`, `plugins/factory/README.md` and `plugins/factory/skills/build/SKILL.md` (none named by a nit). → seed: Rewrap the remaining over-long lines in REFERENCE, the factory README and the build skill
- UNDONE: pre-existing: [context] docs/CONTRIBUTING.md:65: it lists `ship`, `drop`, `base`, `sync`, `preflight` and `findings` as the commands that hand themselves to the change's own script. `OWN_SCRIPT_CMDS` in `scripts/sdlc.py` also holds `resolve`, `run-cases` and `gate`. → seed: CONTRIBUTING's list of own-script commands omits resolve, run-cases and gate
