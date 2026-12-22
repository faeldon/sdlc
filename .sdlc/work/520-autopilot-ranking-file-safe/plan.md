---
id: 520
slug: autopilot-ranking-file-safe
kind: plan
created: 2026-12-22
updated: 2026-12-22
---

# 520 — Autopilot's ranking file is ignored before it is written, and its ranking never pushes the bounds out of the dialog · plan

> Tier 1: the intent's Approach is the spec. A plan because it touches the script, its tests and
> three docs.

## Files to change

- `plugins/factory/scripts/autopilot.py`: `preview()` calls the existing `factory._reports(main)`
  when `ranking["needed"]` or `bounds["seeds"]`, after a refused goal has returned; the ranking
  block of `shown` moves below the guards and `own_line()`, and is capped by a new
  `ranking_block()` at `RANKING_SHOWN` lines. Module docstring and the comments on `RANKING_FILE`.
- `tests/test_autopilot.py`: the two pins, and the new tests.
- `plugins/factory/skills/autopilot/SKILL.md`, `plugins/factory/README.md` (*Autopilot*),
  `AGENTS.md` (*Writes before a WAIT*): what the preview writes, and what `shown` holds.

The cap is 20 seeds. Without the ranking `shown` is at most 15 lines (up to three alternatives),
so with the head, 20 seeds and the "more" line it is 37: the whole text fits the dialog's 40.

## Work order

1. The ignored folder: tests red, the `_reports()` call, green, docs.
2. The bounds first and the cap: tests red, the move and `ranking_block()`, green, docs.

## Tests

- Ignored before it is written: `test_the_ranking_file_is_ignored_before_it_is_written`.
- The preview's only write, and only for a ranking: `test_autopilot_preview_writes_nothing`
  (no ranking needed) and `test_a_preview_for_a_ranking_writes_only_the_ignore_file`.
- Bounds before the ranking, capped: `test_the_preview_shows_the_ranking`,
  `test_a_long_ranking_never_hides_the_bounds`, which also pins that the hash, the `lines`, the
  question and what `--begin` fixes hold all 30.

## Rollback

`git revert` undoes it all. A `.sdlc/reports/.gitignore` a preview left in a host is ignored by
itself and is the one any factory step writes; it can stay.
