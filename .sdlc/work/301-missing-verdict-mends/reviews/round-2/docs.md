VERDICT: PASS

## Notes

The round 2 rework makes no doc false. It adds the landing case: a landing reply with no `VERDICT:` line is now mended, then reasked, then stopped.

**Docs checked against the rework**
- `AGENTS.md` and `plugins/factory/README.md` now cover the no-line case without limiting it to build rounds. Both already said a landing round counts as its own round for mends, which matches `land_verdict()` now using `verdict_unread()`.
- `plugins/factory/skills/land/SKILL.md` still holds. It sends each role a mend names to `land-mend`, and stops on "a reply still unreadable after its one mend", without listing which reply shapes qualify.
- The reworded `WAYS_WHY["mend"]` sentence matches both board fixtures. `docs/REFERENCE.md` doesn't quote the old wording.
- `docs/REFERENCE.md`'s mend cause "verdict or decision lines" still covers the new case.

**Done well**
- The `cmd_land_verdicts` docstring dropped "a reply without a verdict" from the list of stops when it added the case to `mend`, so it doesn't contradict itself.

**What I read**
- **Change folder:** `intent.md`, `plan.md`, `decisions.md` (D1 answered `add it here`), `decision-1.md`, the round 1 docs review and `build/round-2.md`. This is a Tier 1 change, so there is no `spec.md`.
- **Diff:** `git status`, and `git diff` for `AGENTS.md`, `plugins/` and the board fixtures. I didn't read the `tests/test_land.py` diff, since no doc claim depends on it.
- **Docs:** I searched `README.md`, `docs/` and the factory's README, skills and agents for mend, reask and verdict wording. I read the relevant passages of the land and build skills.

I did not run the gate or any tests.
