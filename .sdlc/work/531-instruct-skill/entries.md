# 531-instruct-skill — entries

## [2026-12-22-28] [nit] `instruct --set` can't clear a line's check words or name

Left undone by 531-instruct-skill, filed as a nit when it landed: `factory.py instruct --set` can replace a line's how-to-check words or its name but never clear one: an empty file is skipped. The instruct skill says so and offers a close and a new line. A `--clear check|name` would do it, if anyone wants it.
See .sdlc/work/531-instruct-skill/notes.md in its commit.

Theme: robustness
Paths: plugins/factory/scripts/factory.py, plugins/factory/skills/instruct/SKILL.md
Cost: S
Value: low
Raised by: 531-instruct-skill
