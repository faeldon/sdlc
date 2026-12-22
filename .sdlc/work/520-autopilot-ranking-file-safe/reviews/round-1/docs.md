VERDICT: PASS

## Notes
- NIT: plugins/factory/skills/autopilot/SKILL.md:92: the heading "Step 1 — The bounds and the ranking (writes only the ranking)" leaves out that `--preview` can now write `.sdlc/reports/` and its `.gitignore`. The text under it (lines 106–108) says so correctly, so the edit would be "(writes only the ranking and the ignore file it needs)". {docs S low}

**Done well**
- AGENTS.md, the factory README, the skill and the module and `preview()` docstrings all state the same condition for the new write: a ranking is needed, or `--seeds` names any. That matches the `if` in `preview()`.
- "The `.gitignore` any factory step leaves" was replaced in the places that relied on it, so no reader is left assuming an earlier step has already made it.
- The "first 20 seeds, and how many more" wording matches `RANKING_SHOWN` and `ranking_block()`, and the new order of `shown` is described in the skill and the README.

**What I read and ran**
- I read the change's `intent.md` and `plan.md` (it is Tier 1, so there is no `spec.md`), and `git status` and `git diff` for the README, skill, script and AGENTS.md changes. I did not review the test diff.
- I searched README.md, `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, AGENTS.md, the factory README and the skill for statements about autopilot's preview, ranking, what it writes and `.sdlc/reports`. README.md, `docs/REFERENCE.md` and `docs/CONTRIBUTING.md` showed nothing the diff makes false.
- I read `_reports()` in `factory.py` to check the claim about what gets written.
- I did not run the gate or any tests.
