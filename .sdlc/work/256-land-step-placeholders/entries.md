# 256-land-step-placeholders — entries

## [2026-12-04-38] [idea] Check that `closed`'s `refusals` is always a list before `_record_land()` iterates it

Left undone by 256-land-step-placeholders, carried forward when it landed: pre-existing: plugins/factory/scripts/landing.py:1846: `plain` there is the `refusals` value from `closed`. If that value were ever a plain string rather than a list, `_record_land()` would iterate it character by character. I did not check what `closed` returns, so this is only a possible problem, and not part of this change.
See .sdlc/work/256-land-step-placeholders/notes.md in its commit.
Raised 2026-12-04.
