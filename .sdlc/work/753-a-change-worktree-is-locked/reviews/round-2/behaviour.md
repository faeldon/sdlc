VERDICT: PASS

## Notes
- `checks.md` doesn't exist in this change's folder, so there are no acceptance checks to read.
- The kept change from round 1 was that `_whole()` didn't check comment fields. The rework fixed it:
  - New `_comment_whole()` requires each comment to be a dict with an `id` key, set to an int or None.
  - It requires `body` to be a string, which `view()` calls `.partition` and `.replace` on.
  - It requires `created`, `updated`, `association`, `author` and `url` each to be a string or None, so `_comment_order()` can sort them.
  - `_whole()` also now checks that each holder's `labels` are all strings, that `body`, `title` and `state` are text or None, and that `comments` is a list.
- `view()` reads `h["number"]`, `h["labels"]`, `h["comments"]`, `c["id"]` and `c["body"]`. `_whole()` now guards each of these.
- I didn't run a damaged-cache scenario of my own. I judged the result from reading the code and from the passing tests.

## Evidence
- The gate record `build/round-2.gate.md` is PASS (`./check.sh --round --remote`, exit 0).
- I read `scripts/register_github.py`, `_whole()` and `_comment_whole()`, and the part of `view()` that subscripts holders and comments.
- I ran `pytest tests/test_register_github.py -n 2`: 168 passed.
