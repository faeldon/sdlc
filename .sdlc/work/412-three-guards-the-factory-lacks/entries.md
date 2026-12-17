# 412-three-guards-the-factory-lacks — entries

## [2026-12-17-9] [nit] read `sdlc.py nits` once in `open-seed`

Left undone by 412-three-guards-the-factory-lacks, filed as a nit when it landed: `open-seed` reads `sdlc.py nits` twice when the group holds a nit and the drafts also take one in beyond the group: once in `_group_closed()` and once in `beyond_refusals()`. One reading could serve both.
See .sdlc/work/412-three-guards-the-factory-lacks/notes.md in its commit.

Theme: factory
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: low
Raised by: 412-three-guards-the-factory-lacks
