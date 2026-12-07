VERDICT: PASS

## Notes

Both changes kept from round 1 were made.

- **`plugins/factory/agents/arbiter.md:52-54`:** the line no longer promises that a factory landing reviews the diff again. It says a second review happens only for a change shipped by hand, which matches `plugins/factory/skills/land/SKILL.md` ("The factory's review rounds stand in for ship's review").
- **`plugins/factory/agents/approver.md:10-16`:** only the hand ship is now said to have its own review. The factory landing asks a person on a risk signal and otherwise lands on its own, which matches the land skill's `clear` rule. "On your word alone" is consistent with that.
- **`checks.md`:** the builder narrowed the second check's pattern to "and `/sdlc:ship` shows it". By reading it, the old approver sentence still matches that and the `person at` alternative, and the new hand-ship clause doesn't.

Both round 1 nits are still true:

- NIT: plugins/factory/agents/approver.md:3: the reworded `description` still reads "in the change's worktree,. It recommends only", with a stray `,` before the full stop {docs S low}
- NIT: plugins/factory/agents/reviewer-behaviour.md:55: "after a person has seen each one" does not always hold for the landing now named here. A check changed since the yes can run unattended once the approver and the read-only list clear it, and `reviewer-test.md:52` says the same thing {docs S low}

**Done well:** the rework fixed only the two false sentences. It kept the arbiter's "When in doubt, read more" guidance, and its new reason now supports that guidance.

**What I ran:** `git status`, `git diff` on the agent prompts, and reads of the land skill, `intent.md`, `checks.md`, `notes.md`, the round 2 build report and the gate record (`GATE: PASS`, `./check.sh` exit 0). I ran no tests and no acceptance checks.
