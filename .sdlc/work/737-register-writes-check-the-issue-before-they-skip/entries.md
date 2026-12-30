# 737-register-writes-check-the-issue-before-they-skip — entries

## [2026-12-31-1] [nit] issue() docstring should name 737's reads

Left undone by 737-register-writes-check-the-issue-before-they-skip, filed as a nit when it landed: `scripts/trackers/github.py`'s `issue()` docstring still names only 585's read of an issue someone filed; since 737, `register_github._Run._shown()` and `_post_once()` read through it too, to see whether a recorded write landed. Left alone: the spec keeps the tracker untouched.
See .sdlc/work/737-register-writes-check-the-issue-before-they-skip/notes.md in its commit.

Theme: docs
Paths: scripts/trackers/github.py
Cost: S
Value: low
Raised by: 737-register-writes-check-the-issue-before-they-skip

## [2026-12-31-2] [idea] Use one comment ordering in `_newest()` and `view()`, re-dating the 621 test's comment

Left undone by 737-register-writes-check-the-issue-before-they-skip, carried forward when it landed: `register_github._newest()` orders comments by id, then creation time, while `view()` orders them by creation time, then id. They agree on GitHub, where ids rise as comments are made. In the tests, `test_stopped_notes_are_posted_over_older_ones` seeds an "older" comment dated after the fake's clock, so R11's "passes unchanged" needed the id order there. One ordering for both would mean re-dating that test's comment.
See .sdlc/work/737-register-writes-check-the-issue-before-they-skip/notes.md in its commit.
Raised 2026-12-31.
