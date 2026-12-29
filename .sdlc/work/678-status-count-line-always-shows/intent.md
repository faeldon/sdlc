---
id: 678
slug: status-count-line-always-shows
tier: 1
impact: patch
stage: shipped
created: 2026-12-30
opened: 2026-12-29T23:14Z
updated: 2026-12-30
shipped: 2026-12-30
idea: [2026-12-30-1, 2026-12-30-2]
depends_on:
serves: [O7]
origin: self
---

# 678 — Status shows its seed counts whenever a seed is in progress

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Change 675 left two small things undone in `scripts/sdlc.py`, both noted by its builder.

- **The count line can vanish.** `status` prints `■ Next up`, and under it `Not started: N · In
  progress: M`, only when `next_up` has ranked items, themes, finished milestones or warnings
  (the `if nxt and (...)` test in `cmd_status`). When every open idea and bug is being built and
  no nit is open, none of those holds, so the section and its count line are skipped. The board's
  Seeds drawer still lists those seeds under `In progress`, so the two disagree.
- **Two fallbacks may guard a case that can't happen.** `seed_command()` and `_next_themes()`
  read `r["id"] or r["title"]`, for a register entry with no id. `ENTRY_RE` requires an id, and
  the comment at `OLD_HEADING_RE` says a heading from before ids is "Never an entry". The only
  id-less entry today is one 675's own test injects through `inbox_entries`.

## Outcome

- With one seed in progress and nothing else to put forward, `sdlc.py status` prints `■ Next up`
  and `Not started: 0 · In progress: 1`. With no open entry at all, it prints no `■ Next up`
  section, as today.
- Either no code path can give `seed_command()` or `_next_themes()` an entry without an id, and
  the fallbacks and the test's injected id-less entry are gone; or one can, and the fallbacks
  stay, with a comment naming that path.

- **Moves O7:** `status` and the board agree on the seed counts in every state, and two branches
  for a case the parser rules out are removed or justified.

## Adds or removes

It adds one clause to a condition, and removes two fallbacks if they prove dead. Nothing
underneath could be removed to do the first job: the section is skipped on purpose when the
register holds nothing, and that stays.

## Affected

- **Area:** the register's reading and `status`'s printing, in the core script.
- **Files & components:** `scripts/sdlc.py` (`cmd_status`'s `■ Next up` test, `seed_command()`,
  `_next_themes()`), and the tests that pin them (`tests/test_sdlc.py` or where 675 put its
  `status` and `_next_themes` tests).
- **Downstream:** a person reading `status`, and `/sdlc:status`, which reports from it. No JSON
  key changes: `status --json`'s `next_up` already holds `not_started` and `in_progress`.
- **Contracts:** none. `docs/REFERENCE.md` is checked for a sentence saying when `■ Next up` is
  left out.

## Constraints

- `status` with an empty register prints no `■ Next up` section, as today.
- The ranking and the lines under `Ready to build` and `Needs a decision` don't change.
- The fallbacks go only if every reader of the register is shown to give an id: the file
  (`scripts/register_file.py`), GitHub issues (`scripts/register_github.py`), and a train's
  edits of a checkout's copy. One that can't be shown keeps them.

## Open questions

None.

## Approach

In `cmd_status`, add `nxt["in_progress"]` to the test that prints `■ Next up`, so the section and
its count line show whenever a seed is in progress. A test builds a register whose only open
entry is held by an open change and checks the two lines print; another checks an empty register
still prints no section.

Then trace where the rows `seed_command()` and `_next_themes()` receive come from
(`inbox_entries()`, through `register_of()`'s two backends). If each can only yield an entry
`ENTRY_RE` matched, replace `r["id"] or r["title"]` with `r["id"]` in both, and rewrite 675's
test so it pins the `rule != "nits"` filter with an entry that has an id. If any path can yield
an entry without one, leave the fallbacks, say which path in a comment beside them, and say so
in the builder's report: the second seed is then retired as not needed.
