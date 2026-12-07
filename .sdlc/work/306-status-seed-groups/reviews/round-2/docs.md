VERDICT: PASS

## Notes
- NIT: AGENTS.md:306: the seed folder is listed as read "for the board's seed cards (`seed_drafts()`)", but `next_up()` now reads it too, for status's commands; adding "and Next up's commands" would complete the list {docs S low}
- NIT: docs/REFERENCE.md:661: "A seed another lead's draft folder holds … names that draft" holds for idea and bug lines only. A held nit's row in `status --all` still shows the nits command, so "An idea or a bug" would be exact {docs S low}

**Kept changes:** both were made in `skills/status/SKILL.md:77-83`.
- It now says a `held by seed <lead>'s draft` line is not a command to recommend, and to recommend the lead's line instead.
- It states the new theme-group rule: two or more open entries, at least one an idea or a bug, leaving out what a draft or an open change takes.
- Both match `seed_command()` and `_next_themes()`.

**Done well:** `seed_command()`'s docstring states the draft rules and names the `factory.py` function it copies. `docs/REFERENCE.md`, the status skill, the `status --all` label and the comment in `board.html` all describe the group as the whole theme.

**Read:**
- `git status`, and `git diff` for `docs/`, `scripts/sdlc.py`, `scripts/board.html` and `skills/status/SKILL.md`.
- `skills/status/SKILL.md:55-105` and `docs/REFERENCE.md:650-700`.
- A grep of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, `docs/FEATURES.md` and `docs/PROCESS.md` for the changed behaviour. I searched these rather than reading each one end to end again.
