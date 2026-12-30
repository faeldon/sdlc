# 715-register-edits-reach-their-issue — entries

## [2026-12-30-48] [idea] Supersede earlier records in `_post_once()` so notes and verdicts set back to old text are posted again

Left undone by 715-register-edits-reach-their-issue, carried forward when it landed: `_post_once()` keeps the same fault this change fixes for entries: a seed's design notes (`notes:<id>:<digest>`) or a triage verdict (`verdict:<number>:<digest>`) set back to text an earlier run posted is skipped as `done`, so the newest on GitHub stays the replaced one. The same rule (`_supersede()` on its `done`) would fix it; left out as outside this change's entries.
See .sdlc/work/715-register-edits-reach-their-issue/notes.md in its commit.
Raised 2026-12-30.
