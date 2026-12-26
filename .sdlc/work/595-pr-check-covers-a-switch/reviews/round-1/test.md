VERDICT: PASS

Every Outcome item has a test that would fail without it. The gate record, `build/round-1.gate.md`, shows PASS on `./check.sh --round --remote`, attempts 1 and 2. I ran no tests myself.

## Notes
- **Register line (met, unmet, and issues without the GitHub tracker).**
  - `test_pr_check_s_register_is_met_on_issues_alone` covers it. It checks the file register as unmet whether or not `inbox.md` exists, issues as met, and issues without `archive.target = "github"` as unmet with the reason.
  - The parametrised `test_pr_check_names_each_prerequisite_unmet` adds the exit 1 and the `/sdlc:setup register` hint.
- **Numbers line.**
  - `test_pr_check_s_numbers_stand_above_every_one_history_used` covers it. It is parametrised over a `Close` commit, a change folder and an open worktree, and checks unmet at GitHub's next number 12 and met at 13. The line names both numbers and how many issues short.
  - The parametrised unmet test covers `.sdlc/last-id` with "open and close 2".
  - `test_pr_check_s_numbers_are_unknown_when_github_can_t_say` covers `unknown`, both for a failed `gh` and for no tracker.
- **Ready repo.** `test_pr_check_on_a_repo_that_is_ready` pins that GitHub is asked twice, once for settings and once for the newest number. It also pins that nothing changes here or on GitHub.
- **`land-check` refusal.** The `register` case in `test_an_unmet_prerequisite_refuses_before_the_question` covers it. No test drives a `numbers above history` refusal, but both lines sit in the same `required` list, so that is a small gap.
- **Existing tracker method.** `next_guess()` already existed, so no new tracker method was needed. Core still never calls `gh`.
- **Docs.** The REFERENCE.md diff adds both lines to *To switch* and drops the register limit from *Its limits*.
- **Checks.** There is no `checks.md`, and none is needed.

- NIT: tests/test_land_pr.py:225: add a `numbers above history` case to the `land-check` refusal parametrisation, to pin the second line's refusal as well {tests S low}
