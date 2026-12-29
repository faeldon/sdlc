# Notes

- [x] `status` prints its `■ Next up` section only when there are ranked items, themes, finished milestones or warnings. If every open idea and bug is being built and no nit is open, it prints nothing, so the `Not started: 0 · In progress: N` line never shows, though the board's drawer still lists the held rows under In progress. A small follow-up could print the section whenever `in_progress` is non-zero. → seed: 2026-12-30-1
- [x] No register heading the parser reads (`ENTRY_RE`) can give an entry with no id. R2's test injects one through `inbox_entries` to pin the `rule != "nits"` filter in `_next_themes()`. If id-less entries are gone for good, the `r["id"] or r["title"]` fallbacks in `seed_command()` and `_next_themes()` could go too. → seed: 2026-12-30-2
