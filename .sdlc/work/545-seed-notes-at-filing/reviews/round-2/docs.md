VERDICT: PASS

## Notes
Both docs changes kept from round 1 are in place:
- **`close_cleanup` (`AGENTS.md`, around line 171):** the sentence now counts the filed design notes that `_step_remove_notes()` removes. It matches `scripts/closing.py`, which removes notes only for named entries the committed register no longer holds.
- **Fenced prompts (`docs/REFERENCE.md`, *Output checks*):** both lines now say a prompt line counts only outside a code fence, which matches `_scaffold_left()`. The rework made the same fix in the `AGENTS.md` *Output checks* paragraph.

I found nothing else in the rework that makes a doc false:
- **`open-seed`:** it now removes whatever is at the worktree's notes path before copying. The `AGENTS.md`, factory README and `docs/REFERENCE.md` descriptions, which say the notes are moved there, still hold.
- **Credentials rule:** `/sdlc:idea` and `/sdlc:bug` now forbid a password, token or key in the notes. No doc says otherwise, and the skills are where that rule is needed.

**Nits:** none.

**Done well:** the rework fixed the third copy of the fenced-prompt claim in `AGENTS.md`, which I hadn't flagged.

**What I read:**
- The diff of `AGENTS.md`, `docs/`, the factory README, `factory.py`, `scripts/closing.py`, `skills/bug/SKILL.md` and `skills/idea/SKILL.md`. Part of the `skills/bug/SKILL.md` diff was cut off in the output.
- The round 1 docs review, and `build/round-2.md` with part of its evidence.
- `grep` searches for the affected terms across the four docs. I did not reread `README.md` or `docs/CONTRIBUTING.md` in full.
