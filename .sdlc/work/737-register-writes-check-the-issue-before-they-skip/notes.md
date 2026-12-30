# Notes

- [x] `scripts/trackers/github.py`'s `issue()` docstring still names only 585's read of an issue → nit: 2026-12-31-1
  someone filed; since 737, `register_github._Run._shown()` and `_post_once()` read through it too,
  to see whether a recorded write landed. Left alone: the spec keeps the tracker untouched.
- [x] `register_github._newest()` orders comments by id, then creation time, while `view()` orders → seed: 2026-12-31-2
  them by creation time, then id. They agree on GitHub, where ids rise as comments are made. In
  the tests, `test_stopped_notes_are_posted_over_older_ones` seeds an "older" comment dated after
  the fake's clock, so R11's "passes unchanged" needed the id order there. One ordering for both
  would mean re-dating that test's comment.
