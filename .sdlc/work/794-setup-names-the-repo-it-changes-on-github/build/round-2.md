Fixed the kept change and both nits from round 1. The full gate (`factory.py check 794`) passed on the final code, the four acceptance checks pass, and nothing is committed.

## Kept changes

- **`AttributeError` put back in `pull()`'s handler** (the code, security and test reviewers' line, `scripts/trackers/github.py:788`). The reviewers were right: when I took `AttributeError` back out of `_allows()` in round 1, I used a global replace, and it also stripped `pull()`'s handler. No test covered that, so I wrote one first:
  - `test_a_pull_request_read_in_a_shape_it_can_t_be_is_said_so` in `tests/test_pull_review.py` gives the pull request an `author` that is a plain string, or a null `state`. It asserts the reading comes back as `{why}` only.
  - With the handler still broken, both cases failed with exactly the crash the review described: `'str' object has no attribute 'get'` and `'NoneType' object has no attribute 'lower'`.
  - With `AttributeError` restored, both pass. The diff to `github.py` no longer mentions `AttributeError` at all, so it only touches `ALLOWS_QUERY`, `proposal()`/`_allows()`, `allow_auto_merge()` and the module docstring.
- **Step 5's order of steps** (the code reviewer's nit, `skills/setup/drafts.md:286`). It now says "after `setup-commit` when it ran", so it no longer reads as two orders for one step. I rewrapped the bullet to keep it within 100 columns. The *Auto-merge without a commit* check still passes.

No decisions to raise.

## Evidence

- `uv run --group dev pytest -q tests/test_pull_review.py -k "shape_it_can_t_be"`: 2 failed with the old handler, then 2 passed with it restored.
- `git diff scripts/trackers/github.py | grep -c AttributeError`: 0.
- `uv run --group dev pytest -q tests/test_pull_review.py tests/test_skills.py -k "pull or setup or auto_merge"`: 225 passed.
- `uv run --quiet --script scripts/sdlc.py accept 794`: all checks passed, no problems or warnings, before and after the rewrap.
- `ruff check scripts tests`: clean. `ruff format --check scripts tests`: 263 files already formatted.
- `factory.py check 794`: green, ending "✔ Validation passed". The run also warns that the gate mirror's Actions budget runs out in about 0.6 days, before the month resets on 2027-01-01; raising it by $5 would carry it there.
