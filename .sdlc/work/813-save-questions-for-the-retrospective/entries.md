# 813-save-questions-for-the-retrospective — entries

Retire 2027-01-01-15: taken in by 813-save-questions-for-the-retrospective

## [2027-01-01-21] [idea] retro raises TypeError in a repo with no base branch

Left undone by 813-save-questions-for-the-retrospective, carried forward when it landed: `sdlc.py retro` in a repo with no base branch raises `TypeError` in `_workarounds()` (`_log_blocks()` hands git a `None` revision), before any question is read; it did before this change. R2's no-base case is tested on `_saved_questions()` and `_questions()` for that reason.
See .sdlc/work/813-save-questions-for-the-retrospective/notes.md in its commit.
Raised 2027-01-01.
