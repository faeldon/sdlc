# Notes

## Measurements

R9's figures, each taken by running the bound's own test with the bound set to 0 so its
assertion prints the count (`uv run --group dev pytest -q tests/test_train.py -k
"test_a_driven_train_of_two_starts_few_git_processes or
test_a_driven_trains_steps_read_git_within_their_bound"`), on this worktree before any code
change and again after it, 2026-12-15:

| Count | Before 388 | With 388 | Bound |
| --- | --- | --- | --- |
| Git processes a driven train of two starts (`TRAIN_GIT_BOUND`) | 527 | 508 | 588 → 559 |
| Git calls the steps of a driven train of three start (`STEP_GIT_BOUND`) | 146 | 142 | 175 → 156 |

Each bound is the figure with 388 plus 10%. The train's fall is modest: the driver already ran
every landing step under its own memo (326), the plain reading under one (310) and every
in-process step through `main()`'s (385), so what is left to save there is the few direct calls
that opened none and `_base_factory()`'s repeated `show` across steps.

The suite-wide re-profile (231,968 git processes, 14,498 `rev-parse --verify` for `_base()`,
8,898 `show …:.sdlc/factory.toml` for `_base_factory()` before) is the person's, in the spec's
Verification. Taken 2026-12-15 on this worktree, by the same method as 385's (a pytest plugin
counting each `git` the suite spawns, by subcommand and the last three script frames that
called it; 10 cores, `-n auto`, `--dist load`):

| Count | After 385 | With 388 |
| --- | --- | --- |
| Git processes the whole suite starts | 231,968 | 209,235 (−9.8%) |
| `show …:.sdlc/factory.toml` from `_base_factory()` | 8,898 | 2,960 (−67%) |
| `rev-parse` from `_base()` | 14,498 | not separable |
| Wall | 647 s | 609 s (6,309 passed, 62 skipped) |

`_base()`'s calls now reach git through the memo's own frames, which push `_base` past the
three frames the plugin keeps, so its count can't be read apart from the other `rev-parse`
calls; the total and the `_base_factory()` figure, still within reach, are the measure. The
suite also grew by 7 tests between the two runs.
