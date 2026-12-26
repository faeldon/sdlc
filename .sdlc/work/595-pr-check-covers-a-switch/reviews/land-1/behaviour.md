VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- I didn't run the whole suite. The gate record `build/round-1.gate.md` shows PASS for attempts 1 and 2.

## Evidence
- I read the whole diff against `531a99db`. `cmd_pr_check()` gains two prerequisites in `required`. One is `numbers above history`, from the new `_numbers_line()`. The other is `register`, from `cfg["register"]["backend"] == "issues"` and `backend_problem`.
- `_numbers_line()` takes the highest number the repo has used as the maximum of `last-id`, `_highest`, `_worktree_highest` and `_history_highest`. It compares that with the existing tracker method `next_guess()`, which reads GitHub's newest issue or pull request. It says `unknown` when GitHub can't be read and never guesses `met`.
- The unmet text names the highest used number and GitHub's next one, and says how many issues short GitHub is. It files nothing.
- Core never calls `gh`. A new tracker read wasn't needed, because `next_guess()` already does the job.
- REFERENCE.md's *To switch* list names both new lines. The limit about register commits is gone from *Its limits*.
- **End to end:** I ran `uv run --script scripts/sdlc.py pr-check` in the worktree. The output listed `numbers above history: met` and `register: unmet`, with the do-line `move the register to GitHub's issues: /sdlc:setup register`. The process exited 1, as the Outcome says it should while a line is unmet. This repo's register is a file, so `unmet` is correct.
- **Tests:** I ran the tests in `tests/test_pull_request.py` matching `pr_check`, `numbers` or `register`. 21 passed.
