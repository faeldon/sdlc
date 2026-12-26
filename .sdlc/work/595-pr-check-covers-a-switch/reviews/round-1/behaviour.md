VERDICT: PASS

## Notes
`checks.md` doesn't exist for this change, so there are no acceptance checks to read.

The change uses the existing `next_guess()` on the GitHub tracker rather than adding the new "highest issue" read the intent's Approach describes. `next_guess()` already reads the highest issue or pull-request number, so this meets the Outcome. I did not read `next_guess()`'s body or test it separately. The hand-run below only covers the local-tracker repo.

## Evidence
- **Gate record.** I read `build/round-1.gate.md`. Attempts 1 and 2 both show `GATE: PASS`, scope round, exit 0. I did not run the gate again.
- **End-to-end path.** I ran `sdlc.py pr-check` in the worktree. The repo is on `land = "local"`, with the register still in a file.
  - It lists `numbers above history` as `met`, placed after `numbers`.
  - It lists `register` as `unmet`, with the way on `move the register to GitHub's issues: /sdlc:setup register`.
  - Both lines are in `required`, so the exit code follows from them. The code returns 1 when any required line is unmet.
- **Code read.** `_numbers_line` takes the highest used number from `read_last_id`, `_highest`, `_worktree_highest` and `_history_highest`. It is `unknown` when GitHub can't be read or the tracker has no `next_guess`. When unmet, it names GitHub's next issue, the highest used number and how many issues short GitHub is, and says to open and close issues or wait. It files nothing.
- **Docs.** `docs/REFERENCE.md` adds both lines to the *To switch* list and drops the register limit from *Its limits*.
- **Tests.** The two modified test files (`tests/test_land_pr.py`, `tests/test_pull_request.py`) have 22 passing tests matching `pr_check`, `numbers` or `register`.
