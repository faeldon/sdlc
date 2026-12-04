`plugins/factory/skills/land/SKILL.md` had one conflict, in the frontmatter `description:` line, and it is resolved. The skills tests pass. I did not run the full suite.

- **From 281 (this change):** "ready to ship as one train" becomes "ready to land as one train", the land-first wording that is this change's whole edit to the file.
- **From the earlier changes in the train:** 275 changed the same line to "shipped with the impact its approver proposed or the one the person gives". I kept that clause and applied 281's one-word edit on top of it. 270, 282 and 283 changed nothing on that line.

I removed all conflict markers and edited no other file. I noticed nothing else to report.

## Evidence

$ uv run --group dev pytest -q tests/test_skills.py
