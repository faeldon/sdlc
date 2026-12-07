- KEPT: ux: C1: skills/status/SKILL.md:74-80,165-189: `status` can now print `held by seed <lead>'s draft` where a command goes, but the skill still says to recommend that command as printed. Its "two or more ideas" group rule is also out of date.
- KEPT: docs: C2: skills/status/SKILL.md:77-79: the skill doesn't mention the held line, which is no command, and misstates when `status --all` offers a theme's group and what that group takes.

## Notes

- **Why `untouched` doesn't drop these:** the skill file isn't in the diff, but this change is what makes its text wrong. `seed_command()` now returns the held words, and `_next_themes()` now groups ideas, bugs and nits. `docs/REFERENCE.md` was updated for both, and the skill was not. So neither problem was there before this change.
- **Overlap:** C1 and C2 ask for the same edit to one paragraph, so a single rewrite answers both. Step 3's items 6 and 9, which say to use a line's "own command", should read correctly once that paragraph says a held line is not a command.
- **Caution on C1's suggested wording:** the lead's line names the whole draft group only when the factory is enabled. In `seed_command()`, the `drafts[lead]` expansion is inside the factory branch, so otherwise the line is `/sdlc:intent <lead>` alone. The skill shouldn't say the lead's line always takes the whole draft.
- **What I ran:** `git status`, `git diff`, and reads of `intent.md`, `plan.md`, `decisions.md`, the skill and the start of the gate record, which is `GATE: PASS`. I ran no tests, since both claims can be settled by reading.
