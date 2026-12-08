# 319-designing-card-spec-step — entries

## [2026-12-08-33] [bug] An upgraded factory run's card says next: /sdlc:spec while the factory drafts the spec

Found by the review of 319-designing-card-spec-step.
pre-existing: scripts/board.py:1009: an upgraded factory run at `stage: plan` (`STEP: spec`, paused build track) still says `next: /sdlc:spec`, which points the person to draft the spec by hand although the factory run is the one drafting it

Severity: low
Paths: scripts/board.py

## [2026-12-08-34] [nit] D1's default assumes the `--recheck` gap is "stated in `_spec_progress()`'s docstring", and it isn't.

Raised by the docs review of 319-designing-card-spec-step, round 2: scripts/board.py:659: D1's default assumes the `--recheck` gap is "stated in `_spec_progress()`'s docstring", and it isn't. The docstring names a first draft and a revision as running, but doesn't say that a recheck reads `waiting on you: spec draft` while it runs. One sentence there would make D1's assumption true.

Theme: docs
Paths: scripts/board.py
Cost: S
Value: med
Raised by: 319-designing-card-spec-step (context)
