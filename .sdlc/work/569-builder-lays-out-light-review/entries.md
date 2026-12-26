# 569-builder-lays-out-light-review — entries

## [2026-12-26-12] [nit] read pipeline_counts() once per retrospective

Left undone by 569-builder-lays-out-light-review, filed as a nit when it landed: `scripts/retro.py`: read each closed change's `pipeline_counts()` once per retrospective and hand it to both `_pipeline()` and the escape rate's `by_panel`, instead of reading it in each.
See .sdlc/work/569-builder-lays-out-light-review/notes.md in its commit.

Theme: retro
Paths: scripts/retro.py
Cost: S
Value: low
Raised by: 569-builder-lays-out-light-review

## [2026-12-26-13] [idea] add real `- SKIP REVIEW:` replies to the skipped_reviews() cases

Left undone by 569-builder-lays-out-light-review, carried forward when it landed: `tests/test_run_records.py`: the `skipped_reviews()` cases are shapes the builder invented, since no real `- SKIP REVIEW:` reply exists yet; once the first light runs have them, add a few from a change folder's `build/` (round 1's code nit).
See .sdlc/work/569-builder-lays-out-light-review/notes.md in its commit.
Raised 2026-12-26.
