VERDICT: PASS

The diff removes dead code only: id-less guards in `_standings()`, `next_up()`'s `waits` and `print_status`, plus one test helper. None of the docs I was given mention these branches or the quoted-title fallback. A grep of `AGENTS.md`, `README.md` and `docs/*.md` for them found nothing. Output for every real entry is unchanged, so no command, flag, key or default has moved. The diff adds nothing a reader needs and can't already find.

## Notes
- Done well: the `_standings()` docstring was updated to match ("Each idea and bug, by id"), so the code doesn't keep a stale claim about entries "with an id".
- Read: `intent.md`, the `git diff` and `git status`, and a grep of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`. I didn't read those four docs in full, so a mention that doesn't use these terms could have been missed.
