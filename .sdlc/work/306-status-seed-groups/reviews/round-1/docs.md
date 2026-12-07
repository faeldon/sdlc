VERDICT: CHANGES

- CHANGE: [context] skills/status/SKILL.md:78: it says `status --all` puts the group command "under a theme holding two or more ideas", taking "them all". It is now offered under a theme with two or more open entries, at least one an idea or a bug. It takes the theme's ideas and bugs, then its nits, leaving out any a draft holds and any nit an open change takes in. Lines 75-79 also need the new non-command line: a seed another lead's draft holds shows `held by seed <lead>'s draft`. That matters because line 79 tells the session to recommend "the command `status` names, as printed". Edit lines 77-79 to say: "a seed neither can open names its fix instead (`/sdlc:setup`, or the entry's `Issue:` line to fix), and one another seed's draft holds says `held by seed <lead>'s draft`, which is no command to recommend. `status --all` lists every candidate, grouped by theme, and under a theme holding two or more open entries, one an idea or a bug, the command that takes them as one change (less what a draft or an open change already takes)."

## Notes

- NIT: AGENTS.md:306: the seed folder is listed as read "for the board's seed cards (`seed_drafts()`)", but `next_up()` now reads it too, for status's commands; adding "and Next up's commands" would complete the list {docs S low}
- NIT: docs/REFERENCE.md:661: "A seed another lead's draft folder holds … names that draft" holds for idea and bug lines only. A held nit's row in `status --all` still shows the nits command, so "An idea or a bug" would be exact {docs S low}

**Done well:** `docs/REFERENCE.md` was updated with the code in all three places: the held-seed and draft-lead lines, the new rule for a theme's group (including what it leaves out), and the board drawer's wording. The `seed_command()` and `_next_themes()` docstrings and the `board.html` comment match the new behaviour.

**Read:**
- The change folder's intent, plan and decisions. D1 and D2 are open defaults, and the REFERENCE text matches both.
- `git status` and `git diff`, with `scripts/sdlc.py` read in full.
- The relevant parts of `docs/REFERENCE.md`, `skills/status/SKILL.md`, `skills/intent/SKILL.md`, `plugins/factory/skills/build/SKILL.md`, `plugins/factory/README.md`, `cmd_seed()`, `_other_folders()` and `seed_draft()`.
- `AGENTS.md`, as given in context.
- A grep of `README.md`, `docs/*.md` (including `CONTRIBUTING.md`), the skills, guide and defaults for the changed terms. I found nothing else made false. `README.md` and `CONTRIBUTING.md` were searched this way, not read end to end.
