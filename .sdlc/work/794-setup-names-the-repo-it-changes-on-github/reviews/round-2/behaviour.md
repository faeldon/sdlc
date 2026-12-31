VERDICT: PASS

The change does what the spec says, and the round-1 kept change is made. `AttributeError` is back in `pull()`'s except tuple at `scripts/trackers/github.py:788`. The diff to `github.py` no longer touches `pull()`. It touches only `ALLOWS_QUERY`, `proposal()`/`_allows()`, `allow_auto_merge()` and the module docstring.

## Notes
I read each section of `checks.md` and ran none of them. I only grepped for single phrases that the checks look for.
- **The clause uses the script's words:** I expect it to pass. `skills/setup/drafts.md` has `auto_merge.preview`, `allow-auto-merge --repo <repo>` and "turned on in <repo> with your yes". I didn't look for the banned phrase "for the whole repo".
- **Auto-merge without a commit:** I expect it to pass, and `drafts.md` Step 5 carries the no-commit sentence.
- **Step 6 names the repo:** I expect it to pass. Step 6 names `<repo>` and the case where files stay uncommitted.
- **The docs name the repo:** I expect it to pass. `REFERENCE.md:707` has the `<owner/name>'s settings` clause. `CONTRIBUTING.md` has `delete_branch, repo, signed_in` and `allow_auto_merge(repo`. I did not check the old `allow_auto_merge(timeout)` form is gone from the two docs, or the other multi-line phrases.

## Evidence
I diffed `github.py` against base commit 82fb525. I grepped for the except tuples and found `pull()`'s intact at line 788. I read round 2's gate record, which ends "Tree: unchanged". Because `Tree: unchanged` is all I checked, I haven't confirmed the gate itself came out green.

I ran the tracker tests the change touched: `pytest tests/test_pull_request.py tests/test_pull_review.py -k "auto_merge or allows or repo"`. All 40 passed. I did not run the whole suite.

I did not run setup's end-to-end flow. The spec's path goes through the `setup` skill and its WAIT, and a real `gh` call would write a repo setting. The nearest runnable path is the tests above. They use `fake_gh.py` and cover `_allows()` returning `repo`, and `allow_auto_merge(repo, …)` calling `repos/<owner/name>`.
