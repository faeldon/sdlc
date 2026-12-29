# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-29-5] [idea] The retrospective's figures name code and keep test time

The retrospective's hotspot and pair lists are crowded by docs and tests (3 of the top 10 hotspots
and 1 of the top 10 pairs are code), and its report keeps no test times, so it names neither the
code that costs most nor a slow test. For any host: cut the lists per kind, let the lookback cover
the window, and keep a Tests section with its trend in the committed report. In this repo alone:
read test times from a kept report, since the timed pass runs out its 600 seconds, and add an
indicator printing test processes per code unit.
Scope, evidence and what was turned down are in its design notes, from the research of 2026-12-29.
Theme: retro
Raised 2026-12-29.

## [2026-12-29-6] [idea] A survey of tests and structure the retrospective points at

The retrospective's pruning pass names at most ten slow cases and reads no test or code. Add one
read-only skill that reads the costliest test files, the test harness and the functions the tests
pay for, has a second reader try to refute each finding, and writes one report with a Tests list
and a Code list, printing the seeds for the person to file. One question prices its agent runs
first, and the retrospective names the command when a deeper look is due.
Scope, evidence and what was turned down are in its design notes, from the research of 2026-12-29.
After: 2026-12-29-5
Theme: retro
Raised 2026-12-29.

## [2026-12-29-10] [idea] Fold the docs pass's file listing into the shared diff reading

Left undone by 671-sdlc-commands-read-git-once, carried forward when it landed: `_docs_applies()` lists every file in the change's checkout (`ls-files --cached --others`) once in each `preflight` and `ship`, beside the diff those commands now read once. It answers another question than the diff's, so 671 left it; a reading that holds both could fold it in.
See .sdlc/work/671-sdlc-commands-read-git-once/notes.md in its commit.
Raised 2026-12-29.

## [2026-12-30-1] [idea] Print status's Next up section whenever seeds are in progress

Left undone by 675-seed-filters-say-where-each-seed-is, carried forward when it landed: `status` prints its `■ Next up` section only when there are ranked items, themes, finished milestones or warnings. If every open idea and bug is being built and no nit is open, it prints nothing, so the `Not started: 0 · In progress: N` line never shows, though the board's drawer still lists the held rows under In progress. A small follow-up could print the section whenever `in_progress` is non-zero.
See .sdlc/work/675-seed-filters-say-where-each-seed-is/notes.md in its commit.
Raised 2026-12-30.

## [2026-12-30-2] [idea] Drop the id-less entry fallbacks in seed_command and _next_themes

Left undone by 675-seed-filters-say-where-each-seed-is, carried forward when it landed: No register heading the parser reads (`ENTRY_RE`) can give an entry with no id. R2's test injects one through `inbox_entries` to pin the `rule != "nits"` filter in `_next_themes()`. If id-less entries are gone for good, the `r["id"] or r["title"]` fallbacks in `seed_command()` and `_next_themes()` could go too.
See .sdlc/work/675-seed-filters-say-where-each-seed-is/notes.md in its commit.
Raised 2026-12-30.
