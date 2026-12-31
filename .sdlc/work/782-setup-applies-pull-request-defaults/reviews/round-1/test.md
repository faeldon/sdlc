VERDICT: PASS

I judged the tests from the diff and the gate's record. I didn't run any tests or checks.

## Notes

**Requirement coverage**
- **R1:** `test_git_direct_takes_three_roles_and_warns_on_any_other` gains `"none"`, kept with no warning. Its warning now names all four values. `test_a_direct_that_names_nobody_reads_no_role_and_offers_nothing` covers `floor: "none"`, no role read, not offered, the "names nobody" why, close's `--check`, and the unset key's `direct` staying null. Both fail without the change.
- **R2:** `test_direct_is_unchosen_only_on_github_through_pull_requests_with_no_key` runs the full 2×3×3 truth table. It stubs `subprocess.run` to prove the function reads no git, and adds a file that won't parse.
- **R3:** `test_readiness_asks_for_direct_on_a_repo_landing_through_pull_requests` covers absent on a local tracker, absent on `land = "local"`, `missing` with `complete` false, `ok` with admin, and `none: nobody lands directly`.
- **R4:** `test_an_unchosen_direct_keeps_the_nudge_until_one_is_written` covers the nudge, then `admin` and `none` each clearing it. The old `("github", "pr")` row left the existing test, as the new behaviour requires.
- **R5:** `test_pr_check_says_what_auto_merge_would_wait_on` has seven parametrized rows. It covers a required check, an approving review, classic protection, count 0, no checks and no reviews, unreadable rules, and a denied read. Each row asserts the exit stays 0. The `unmet` row asserts the `do` text: by hand, the ruleset on main, direct landing and bypass. `test_pr_check_s_advice_never_fails_it` now expects `unmet` five times.
- **R6:** `test_pr_check_makes_no_call_that_writes` runs both forms and asserts on the fake `gh` call log. It first asserts the classic-protection reviews read actually happened, so the test isn't vacuous.
- **R7:** `test_pr_check_for_setup_says_what_a_pr_answer_brings` covers allowed on, off with admin, off with maintain, and the role unreadable. It checks one role read and the offer text, and that plain `pr-check` has no part and reads no role. A first-setup test covers the assumed GitHub tracker, and a locally tracked repo is offered nothing.
- **R8:**
  - One test covers the success path with a single PATCH and a read-back.
  - A second covers already-on with no write.
  - A parametrized test covers the five refusals: a local tracker, GitHub unreadable, maintain, GitHub's own refusal, and a re-read that still says off.
  - All assert on the call log.
- **R9:** `test_only_setup_turns_auto_merge_on` greps the named files and skills' side files. It checks the command isn't in `READ_ONLY` or `ALLOW_RULES`, and that setup holds the exact rule.
- **R12:** `test_allow_auto_merge_is_on_the_feature_map` covers the feature-map requirement.
- **R10, R11, R12 prose:** each has a `checks.md` section, and the sections suit acceptance checks. They grep short tokens, or use `-z` with `[[:space:]]+`, so a rewrap won't break them. Each would fail only on a revert, and none writes to the tree.

**What I expect of the checks**
- All three sections should exit 0.
- Each pattern targets text the change added. I didn't run them.

**The gate**
- `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, scope round, exit 0, tree unchanged).
- I did not quote a test count, because the tail I read didn't show one.

- NIT: tests/test_pull_request.py `_patches`: it filters on `"-X"` or `"--method"`, so a write sent another way wouldn't show. `_writes` for R6 is stricter, so the gap is small. {tests S low}
