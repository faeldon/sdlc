VERDICT: PASS

I found nothing to change. I read the code and the tests but ran no tests.

- **R1–R5, spec prompt and agent output:** `SEED_NOTES`, `CHANGE_NOTES`, the `notes` part and its `PROMPT_PARTS` entry are in place. `seed_spec_prompt()` and `_task_prompt()` append the notes part on a first draft, an upgraded draft and a `--revise` run, and never on a `--recheck`. With no notes file the prompt is the same as before. `agent` reports `notes` as the path sent, or null.
- **R6, unignored notes:** `notes_refusal()` runs `_reports()` and then `git check-ignore -q`. `cmd_agent` calls it before `_task`, so a refusal runs no session and writes no run record. The seed spec run makes the same check.
- **R7–R9, `start` and `shown`:** `start` gives `notes` and makes `.sdlc/reports/` ignore itself only when it has no refusals. `seed_preview()` adds the one `Design notes:` line only when notes exist. `shown` records the notes' hash or null. `_shown_refusals()` treats a missing key as null, so an old `shown` still opens.
- **R10, `open-seed`:** the notes move to `tree/.sdlc/reports/notes.md` after `_reports(tree)`. A rerun skips the shown-hash check once `opened` exists, so a rerun after the move can't refuse for missing notes.
- **R13–R16, skills, agent file and docs:** the build skill, spec skill, spec-writer agent, factory README and AGENTS.md all cover what the spec asks.
- **R17, no notes:** `tests/test_factory_seed.py` and `tests/test_prompts.py` have a test for each R-case. The round-1 gate record (`build/round-1.gate.md`) is `GATE: PASS`.

## Notes
- DECISION D1 (the builder's open default) is `start --for build` writing the ignored `.gitignore` on every build, a restart or patch round included. I agree with it, because R7 words it that way and the file is harmless.
- NIT: plugins/factory/skills/build/SKILL.md:~462: the "With `hold_only` there is no spec draft to revise…" line now runs past the wrapped width after the inserted notes sentence. {style S low}
- NIT: plugins/factory/skills/build/SKILL.md:~480: the "before the yes, all in the seed folder, each deciding nothing. **A no** (…" line also overruns the wrapping. {style S low}
- Done well: `_notes()` only counts lines and the script never reads what the notes say. The notes go to the ignored worktree path and never into a committed folder. The refusal text names the path and the fix.
