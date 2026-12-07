VERDICT: PASS

## Notes

No doc the prompt names is made false by this diff, and the new behaviour is described where a reader would look.

**Done well**
- `AGENTS.md`, `plugins/factory/README.md` and the build skill all gained the "no line at all" case in the same change.
- `AGENTS.md` and the factory README limit that case to the build loop. This matches the code and `notes.md`, which records that the landing still mends only lines that disagree. The land skill's wording therefore stays true.
- The docstrings of `unanswered()`, `verdict_unread()` and `cmd_verdicts` say how the new case differs from `preamble()`.

**What I read**
- **Change folder:** `intent.md`, `plan.md` and `notes.md`. It has no `spec.md` (Tier 1) and no `decisions.md`.
- **Diff:** `git status`, and `git diff` for `AGENTS.md` and `plugins/`.
- **Docs:** `AGENTS.md` came with the session context. I searched `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for mend, reask, verdict and decision wording rather than reading them end to end. I also searched the factory's skills and agents.
- **Passages read in full:** the stop and mend section of `plugins/factory/skills/build/SKILL.md`, and the evidence rules and loop-state table in `plugins/factory/README.md`.

I did not run the gate or any tests.
