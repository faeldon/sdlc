DECISION: READY

**Why:** The change moves Step 3's "What the loop does" section into `plugins/factory/skills/land/steps.md` unchanged. `SKILL.md` drops from 32,977 to 25,654 bytes, which beats the 7,000-byte target, and `FACTORY_BUDGETS` is untouched. All three reviewers (code, docs, behaviour) passed round 1 with nothing blocking. The gate passed, and `checks.md` has four checks that prove each requirement. Three failed before the move and passed after it. The fourth, the unchanged budget, is a guard that passed both times. The commands the session runs, the loop start and the one WAIT all stay in `SKILL.md`.

**Open items:** none. Two low nits (F1, F2) are already marked `minor` in `findings.md`: the long `commit` lines weren't re-wrapped, and the title repeats the bold heading. Both come from keeping the text "as written".

**Decisions to confirm:** none. There is no `decisions.md` ledger for this change.

- SHOWN: `steps.md` line 25 mentions `sdlc.py ship` in prose, inside the moved `commit` bullet. The side-file test accepts it and it isn't a command to run — it came across as written.
- SHOWN: The gate warned that the mirror's Actions budget runs out on 2026-12-28, before the month resets. Gates fall back to local until the billing limit is raised.
- SHOWN: Behaviour review was skipped on purpose, because the diff moves prose and the tests that read it. Nothing in the script changes.

**For the person at ship:**
- Look first at the `SKILL.md` replacement sentence (about lines 262–265) and the opening note in `steps.md`.
- Then look at the test edits in `tests/test_skills.py` (`_land_as_run` splice, `filed_nits`, nit-marker file list) and `tests/test_retro.py` (branches set).
- No published interface is touched.
- The code reviewer could not find a separate side-file paragraph in `SKILL.md`. The builder left it alone because the new pointer already names `steps.md` with its reading condition.

- IMPACT: none — it moves skill prose into a side file. Nothing anyone receives changes.

There is no `notes.md`, and the builder reports nothing left over, so there are no `- UNDONE:` items. No irreversible paths were named, so there are no `- RECOVER:` lines.
