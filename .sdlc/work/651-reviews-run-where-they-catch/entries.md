# 651-reviews-run-where-they-catch — entries

## [2026-12-28-25] [idea] Keep left-out review names on the board's closed landing card

Left undone by 651-reviews-run-where-they-catch, carried forward when it landed: The board's landing card names the review it left out only while the step record carries `LEFT-OUT:`; once `land --close` writes its own step, the past row shows plain `review`. A later change could keep the left-out names on the closed card too.
See .sdlc/work/651-reviews-run-where-they-catch/notes.md in its commit.
Raised 2026-12-28.

## [2026-12-28-26] [idea] Default test_train fixtures to the light review depth

Left undone by 651-reviews-run-where-they-catch, carried forward when it landed: `tests/test_train.py` drives most landing reviews on full-depth fixtures; after R1 those that need a landing review opt into the light depth (`_three(..., light=True)`, `LIGHT_PATH`). A fixture default of light would read closer to most real runs, at the cost of touching every train test at once.
See .sdlc/work/651-reviews-run-where-they-catch/notes.md in its commit.
Raised 2026-12-28.

## [2026-12-28-27] [idea] Word the build question's skippable-reviewer clause for one or several

Left undone by 651-reviews-run-where-they-catch, carried forward when it landed: The build question and preview say "less any of behaviour its builder's first report skips" now that the light depth offers one skippable reviewer at either tier (a Tier 1 read so before 651). The builder's prompt is worded for one or several (`skip_part()`); the question's clause, which the build skill quotes, could be too.
See .sdlc/work/651-reviews-run-where-they-catch/notes.md in its commit.
Raised 2026-12-28.

## [2026-12-28-28] [nit] unlink each wanted PNG before shooting, so a planted file can't stand in for a shot whose command wrote nothing

Raised by the security review of 651-reviews-run-where-they-catch, round 2: plugins/factory/scripts/factory.py:16004: unlink each wanted PNG before shooting, so a planted file can't stand in for a shot whose command wrote nothing

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 651-reviews-run-where-they-catch (contract)
