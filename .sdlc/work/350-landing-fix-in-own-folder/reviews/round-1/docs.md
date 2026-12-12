VERDICT: PASS

## Notes

- NIT: plugins/factory/README.md:185: the new sentence about `checks.md` now sits just before "Your words for it go into…", so "it" reads as `checks.md`, not the fix; say "Your words for the fix" and rewrap the long line {docs S low}
- NIT: plugins/factory/skills/land/SKILL.md:295: "a `checks.md` it changed goes through `checks` before any `accept`" (and README.md:185, "goes to the approver before it runs") leaves out one case: a changed command that isn't on the read-only list stops at `accept` without reaching the approver (`checks_clearance()`). Nothing runs unapproved, and the `checks` and `accept` entries already say this, so adding "when read-only, else the loop stops" would be enough {docs S low}

**Done well**
- Both docs that describe a landing fix (the factory README and the land skill's `fix` step) now say which documents count and that run records don't.
- The README says plainly that an edit to `spec.md` still stops the run, so it doesn't promise what `WATCHED` forbids.
- The `cmd_land_fix()` docstring and the reworded refusal match the new behaviour.
- The existing sentence "with no such answer, an empty fix still stops" still holds.

**What I read**
- The change: `intent.md`, `plan.md`, `decisions.md` (D1 and D2 are open defaults, not raised again here), and `git status` and `git diff`. This is Tier 1, so there is no `spec.md`.
- Docs:
  - `AGENTS.md`, from the session context.
  - `plugins/factory/README.md` and `skills/land/SKILL.md`, the passages around the change.
  - `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, searched by grep for landing-fix wording and `checks.md`, not read in full. I found nothing in them that the diff makes false.
- Code: `checks_clearance()` in `landing.py`, and `WATCHED` and `session_edits()` in `factory.py`.
- I ran no tests or gate.
