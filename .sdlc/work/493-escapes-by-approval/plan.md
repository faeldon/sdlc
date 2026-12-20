# 493 — Plan

> Tier 1 with an Approach touching several files, so a plan: the files, the slices, the tests.

## Files to change

- `scripts/retro.py`
  - `APPROVALS` and `_approval(rec)` beside `WAYS`/`_way()` and `HANDS`/`_hand()`.
  - `bugs_retro()`: `approval_of` beside `way_of`/`hand_of`, an `approval=` filter on
    `window_rate()`, `now["by_approval"]`.
  - `_version_rates()` split into a shared `_version_split(history, hits, today, count, ratio)`
    (the horizon, `shown`/`not_yet` rule, once), which `_version_rates()` calls with each
    attributed bug's `(introducer, reported)` and the rework split calls with each link's
    `(reworked, later change's close_date)`. `_version_rates()`'s output is unchanged.
  - `_rework()`'s nested `link()` lifted into `_declared_links(changes, closed, gone)`, so the
    all-history links the version split counts come from the same rule as the window's.
  - `rework_splits(changes, rework, history, today)`: `by_approval` over the window's links and
    changes, `by_version` over every declared link in history.
  - `process_views()`: a `splits` keyword merged into `process["rework"]`; `retro()` passes it.
  - The report: `_approval_text()` after `_by_hand_text()` in the escapes part, and
    `_rework_splits_text()` after the rework table.
- `skills/retro/SKILL.md` Step 0: the `bugs` and `process` bullets name the new keys.
- `docs/REFERENCE.md` *Retrospectives*: the two new splits.
- `tests/test_retro.py`: the splits on a scratch history. `tests/test_bugs.py`: the two tests
  that pin `rate.window`'s exact keys learn `by_approval`.

Reused: `_plugin_version()`, `_version_order()`, `_share()`, `_table()`, `sdlc.names_change`,
`sdlc._days_between`, `sdlc.closed_changes` (under `retro()`'s git memo, so the history read is
the one `bugs_retro()` already made).

No new template heading: the tables are built inside the existing `{{escapes}}`/`{{rework}}`
values, so `templates/retro.md` and `TEMPLATE_READS` are untouched.

## Work order

1. **Escapes by approval.** Test: person, auto, autopilot and a hand ship, each with a fixed
   bug; `rate.window.by_approval` gives each class one escape over one change, `unrecorded` none.
   Then `_approval()`, the filter, the key. Then the report's table.
2. **Rework by approval.** Test: the same history with declared links; each link counted under
   its reworked change's class. Then `rework_splits()` with `by_approval`, wired through
   `process_views()`.
3. **Rework by version.** Test: two versions, one past the horizon and one young; the old one
   shown with its links, the young one `not_yet`. Then `_version_split()` shared with
   `_version_rates()` (the existing `by_version` tests in `tests/test_bugs.py` pin it unchanged),
   and `_declared_links()` lifted out of `_rework()` (the existing rework tests pin it).
4. Report text for both rework splits; SKILL.md and REFERENCE.md.

## Tests

- `test_escapes_are_split_by_who_approved_the_landing`: Outcome's escapes by approval, and that
  `autopilot` is in neither `auto` nor `person`.
- `test_rework_links_are_split_by_the_reworked_change_s_approval`: rework `by_approval`.
- `test_rework_links_by_version_follow_the_escape_horizon`: rework `by_version`, a young version
  `not_yet`.
- `test_the_report_shows_the_approval_and_rework_splits`: the report's tables.

## Rollback

Read-only figures: `git revert` undoes it all. Reports committed while it stood keep the new
keys; the next retrospective reads `last` by its scorecard, which this doesn't touch.
