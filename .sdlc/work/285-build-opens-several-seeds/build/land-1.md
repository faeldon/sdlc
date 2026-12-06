I resolved the one conflict, in the frontmatter of `plugins/factory/skills/build/SKILL.md`. No markers remain, and the skills tests pass.

**What I kept from each side**
- **`description` (the only line that really conflicted):** I took main's wording (HEAD) as the base. That includes its new ending, "ready for the person to land with /sdlc-factory:land", and its "Not for committing or landing (/sdlc-factory:land … or /sdlc:ship by hand only for a change land refuses)" clause. I replaced its single-seed sentence with 285's. It now reads "Given one or more register ids … opens those seeds as one change behind the same one question, as /sdlc:intent <id> <id> does (ideas, bugs and a theme's nits alike), drafting the intent (and a Tier 2's spec) privately first…".
- **`argument-hint`:** I took 285's version, "one or more register ids (YYYY-MM-DD-N …) — the seeds to open and build as one change". Main's side only said "a register id … the seed".
- **What I couldn't keep:** nothing. The two sides touched different parts of the description, so both hold.

I didn't look at the rest of the file, and I made no other edits. The conflict covered only those lines. I also didn't read the two specs or diffs, so I haven't checked the body of the skill against the new description.

## Evidence

$ grep -c '^<<<<<<<\|^>>>>>>>' plugins/factory/skills/build/SKILL.md
$ uv run --group dev pytest tests/test_skills.py -q -n auto
