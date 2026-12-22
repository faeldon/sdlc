VERDICT: PASS

## Notes

No doc I read says anything false after this diff, and I found no missing `[context]` entry.

**Done well**
- `plugins/factory/README.md` (*Autopilot*, around line 1514) now says the cut line also counts the cut seeds the supervisor judged in scope, "when any". That matches `ranking_block()`, which adds nothing when the count is zero.
- `plugins/factory/skills/autopilot/SKILL.md` says the same from the session's side ("how many of those you judged in scope").
- The `ranking_block()` docstring is updated, and its note that the hash and `lines` stay the whole file's still holds.
- The count compares against lowercase `"judged"`, and the parser lowercases `by` (`autopilot.py:455`), so "Judged" written in a ranking file is still counted.

**Read**
- **Change folder:** `intent.md`. It is a Tier 1 change, so there is no `spec.md` or `plan.md`, and there is no `decisions.md`.
- **Diff:** `git status` and `git diff`. The first run exited 75 because the machine's slots stayed short; the retry ran.
- **Docs:** `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`. I searched them, plus `docs/FEATURES.md`, `docs/PROCESS.md` and the factory README, for the ranking and judged wording rather than reading them end to end. `AGENTS.md` was also already in my context, and nothing in its autopilot text describes the cut line.
- **Other checks:** I searched for `CLAUDE.md` and `AGENTS.md` files and grepped `autopilot.py` for how `by` is parsed and shown.
