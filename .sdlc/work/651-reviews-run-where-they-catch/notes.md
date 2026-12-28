# Notes

## Left for later

- [x] The board's landing card names the review it left out only while the step record carries → seed: 2026-12-28-25
  `LEFT-OUT:`; once `land --close` writes its own step, the past row shows plain `review`. A later
  change could keep the left-out names on the closed card too.
- [x] `tests/test_train.py` drives most landing reviews on full-depth fixtures; after R1 those → seed: 2026-12-28-26
  that need a landing review opt into the light depth (`_three(..., light=True)`,
  `LIGHT_PATH`). A fixture default of light would read closer to most real runs, at the cost of
  touching every train test at once.

- [x] The build question and preview say "less any of behaviour its builder's first report → seed: 2026-12-28-27
  skips" now that the light depth offers one skippable reviewer at either tier (a Tier 1 read so
  before 651). The builder's prompt is worded for one or several (`skip_part()`); the question's
  clause, which the build skill quotes, could be too.

## Found while building

- `base_shots_dir()` named `.sdlc/reports/` without `_reports()`, so on a host where that folder
  didn't exist yet the base set landed untracked in the change's diff (and in `_changed_paths()`).
  `take_base_shots()` now makes the folder with its `.gitignore` first; the R12 test pins it.
- `land_parts()` reads `_rounds_at_depth()` once for both the nits and the R4 trim line, which
  kept the train's git-call budgets (`READING_GIT_BOUND`, `TRAIN_GIT_BOUND`) where they were.
