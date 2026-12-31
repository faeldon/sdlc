VERDICT: PASS

## Notes

- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The intent is Tier 1 and names no command a person would run. I ran the closest path, the change's own tests for each of the three bugs.
- I did not run the suite. The gate record `build/round-1.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, Scope: round, exit 0).
- I did not run the new tests against the old code (`363ac61e`), so "each case fails on today's code" is unconfirmed.

## Evidence

I read the diff against `363ac61e` for `landing.py`, `factory.py`, `train.py`, `patch_round.py`, the two prompts and the tests. It matches the Approach.

- **Reviewed-content reach.** `land_unreviewed()` and `patch_unreviewed()` now share `_review_reach()`. A reviewed patch round clears a path only when the round changed it and opened on content already reviewed. A round whose ask record, snapshot or opening tree can't be read adds nothing. `patch_unreviewed()` returns None when git can't read the commit or the fork point.
- **Split files.** `split_sides()` in `factory.py` reads both sides since the merge base. A file counts only if a commit moved at least 3 substantive lines into it. The resolver's prompt gets a `split` part. `cmd_resolve` merges the split files into the same `moved` list the deleted file's case uses, so they pass the fence and are staged.
- **Gate limit.** `patch_verdicts()` and `_train_verdicts()` now check `len(attempts) > PATCH_FIXES` before the `patch-<k>.fixes` count.

I ran the new and affected tests, selected by `-k "reviewed_patch_round or put_back or third_red or split or unreviewed"`, with 2 workers. Result: 12 passed in 8.33s. They cover:

- a reviewed round clearing only what it changed on reviewed content;
- a put-back change keeping an edit a reviewed round opened on;
- a round stopping at its third red gate whatever its fixes file says;
- a split file's conflict carrying the edit to where its lines went.
