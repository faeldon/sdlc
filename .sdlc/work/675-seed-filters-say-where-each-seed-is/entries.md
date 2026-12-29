# 675-seed-filters-say-where-each-seed-is — entries

## [2026-12-30-1] [idea] Print status's Next up section whenever seeds are in progress

Left undone by 675-seed-filters-say-where-each-seed-is, carried forward when it landed: `status` prints its `■ Next up` section only when there are ranked items, themes, finished milestones or warnings. If every open idea and bug is being built and no nit is open, it prints nothing, so the `Not started: 0 · In progress: N` line never shows, though the board's drawer still lists the held rows under In progress. A small follow-up could print the section whenever `in_progress` is non-zero.
See .sdlc/work/675-seed-filters-say-where-each-seed-is/notes.md in its commit.
Raised 2026-12-30.

## [2026-12-30-2] [idea] Drop the id-less entry fallbacks in seed_command and _next_themes

Left undone by 675-seed-filters-say-where-each-seed-is, carried forward when it landed: No register heading the parser reads (`ENTRY_RE`) can give an entry with no id. R2's test injects one through `inbox_entries` to pin the `rule != "nits"` filter in `_next_themes()`. If id-less entries are gone for good, the `r["id"] or r["title"]` fallbacks in `seed_command()` and `_next_themes()` could go too.
See .sdlc/work/675-seed-filters-say-where-each-seed-is/notes.md in its commit.
Raised 2026-12-30.
