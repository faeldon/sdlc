# 546-major-release-is-the-persons-decision — entries

Retire 2026-12-23-18: taken in by 546-major-release-is-the-persons-decision
Retire 2026-12-23-20: taken in by 546-major-release-is-the-persons-decision

## [2026-12-24-11] [nit] say close, not ship, deletes a fixed bug's register entry

Left undone by 546-major-release-is-the-persons-decision, filed as a nit when it landed: pre-existing: [context] docs/REFERENCE.md:1027: it says `sdlc.py ship` deletes a fixed bug's register entry with the fix. Ship edits nothing in the register and only reports "close retires bug …"; `/sdlc:close` deletes the entry in the `Close` commit, as REFERENCE.md:976-982 already says. The edit is to replace "`sdlc.py ship` deletes it with the fix, and `/sdlc:close` writes" with "`/sdlc:close` deletes it in the `Close` commit and writes".
See .sdlc/work/546-major-release-is-the-persons-decision/notes.md in its commit.

Theme: docs
Paths: docs/REFERENCE.md
Cost: S
Value: med
Raised by: 546-major-release-is-the-persons-decision
