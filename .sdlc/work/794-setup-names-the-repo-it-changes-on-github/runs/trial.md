TAKEN: 2f7acd26179d966a
FILED
VERSION: 2.1.352
HEAD: 82fb52554867e4737b0a93d22aec9fa9e03df00a
FINDING: scripts/trackers/github.py:788: `pull()` now crashes on a malformed reply from GitHub where it used to return `{why}`. The diff took `AttributeError` out of the except tuple, which has nothing to do with this change. `pr["state"].lower()` and `(pr.get("author") or {}).get(...)` still raise `AttributeError` when `state` or `author` is not the expected type. Fix: put `AttributeError` back in the except tuple. Failure scenario: `gh pr view` returns JSON whose `author` is a string, or whose `state` is null or a number. `pull()` raises an uncaught AttributeError, so `/sdlc:review-pr` and `checkout` fail with a traceback instead of "couldn't read pull request N".
