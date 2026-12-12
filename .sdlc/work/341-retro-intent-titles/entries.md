# 341-retro-intent-titles — entries

## [2026-12-12-10] [idea] Isolate test_adoption's narrowed-PATH tests from the machine's git signing config

Left undone by 341-retro-intent-titles, carried forward when it landed: `test_adoption.py`'s narrowed-PATH tests could run git with `commit.gpgsign=false` (or `GIT_CONFIG_GLOBAL` pointed at an empty file), so a signing setup on the machine can't fail them.
See .sdlc/work/341-retro-intent-titles/notes.md in its commit.
Raised 2026-12-12.
