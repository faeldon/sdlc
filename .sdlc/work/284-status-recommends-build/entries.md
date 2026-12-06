# 284-status-recommends-build — entries

## [2026-12-06-1] [idea] status: don't name build for a seed another lead's draft folder already holds

Left undone by 284-status-recommends-build, carried forward when it landed: `seed_command()` copies only the refusals of `cmd_seed()` that hang on the seed itself (a register id, a `#N` `Issue:` line, an ignored `.sdlc/work/`). A seed already held by another lead's draft folder under `.sdlc/reports/seeds/` is still named for build, which refuses it with "build it there"; reading those folders from core would be a new copy of a factory record.
See .sdlc/work/284-status-recommends-build/notes.md in its commit.
Raised 2026-12-06.

## [2026-12-06-2] [idea] status: let a theme's group command take its bugs and nits too

Left undone by 284-status-recommends-build, carried forward when it landed: A theme's group command takes its ideas only, as it did; build now takes bugs and nits in a group too, so a theme could offer them all as one change.
See .sdlc/work/284-status-recommends-build/notes.md in its commit.
Raised 2026-12-06.
