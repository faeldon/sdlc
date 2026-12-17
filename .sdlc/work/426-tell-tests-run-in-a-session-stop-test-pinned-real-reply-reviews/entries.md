# 426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews — entries

Retire 2026-12-17-18: taken in by 426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews
Retire 2026-12-17-19: taken in by 426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews

## [2026-12-17-21] [nit] Drop the redundant `pre` half of `_train_stop()`'s `committed`

Left undone by 426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews, filed as a nit when it landed: `_train_stop()`'s `committed = mine.get("pre") or _landing_commit(tree, name) is not None` (`plugins/factory/scripts/landing.py`): the `pre` half is redundant. A change with `pre` set is put back to `pre` (`_back_to()`), which is its landing commit, so `_landing_commit()` is already true there; no test can fail on deleting it. Drop it to `_landing_commit(...) is not None` alone, in a change that may touch production code (426 touched none).
See .sdlc/work/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews/notes.md in its commit.

Theme: simplify
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: low
Raised by: 426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews
