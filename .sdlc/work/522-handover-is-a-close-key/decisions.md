# Decisions

- [x] R1 (person, patch): the landing gate failed because, combined with 519 on main, plugins/factory/skills/land/SKILL.md is 33003 bytes, past test_skills.py's 33000 budget. Main's copy (git show main:plugins/factory/skills/land/SKILL.md) is 32998 bytes and this change adds 5. Shorten the land skill's wording, ideally in lines 519 didn't touch, so main's copy plus this change's edits is at least 150 bytes under the budget. Keep every rule and command it states.
