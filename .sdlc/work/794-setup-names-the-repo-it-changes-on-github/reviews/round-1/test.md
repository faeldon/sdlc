VERDICT: PASS

No CHANGE or DECISION to raise.

## Notes

- **R1:** `test_proposal_of_none_says_what_the_repo_allows` asserts the full dict with `repo`. It asserts `repo` is None on the failed read and the signed-out path. It counts exactly one `gh` call, so a second call would fail it.
- **R2, R3:** `test_pr_check_for_setup_says_what_a_pr_answer_brings` asserts the named offer and the repo name in `preview`. It asserts `preview` is None wherever there is no offer. The new `test_no_clause_is_offered_without_the_repo_s_name` withholds `nameWithOwner` and checks that `offer`, `preview` and `repo` are all null. It also checks that `do` holds `AUTO_MERGE_WHERE` and "name couldn't be read".
- **R4:** `test_allow_auto_merge_needs_the_repo_named` covers the missing flag through argparse. A parametrized test covers `a/b/c`, `../x`, `x`, empty, `x/..` and `x/y z`, and asserts the `gh` call count is unchanged for each.
- **R5:** `test_allow_auto_merge_refuses_another_repo_than_the_one_named` runs with the setting both off and on. That covers the check order, so a mismatch is never reported as already on. It asserts no PATCH, both names in `why`, `AUTO_MERGE_WHERE`, and that the name compares case-insensitively.
- **R6:** `PATCH` in the tests is now `repos/acme/reopen-drafts`, and the fake only answers an explicit `repos/` path. A leftover `{owner}/{repo}` placeholder would fail `test_allow_auto_merge_turns_the_setting_on_with_one_call`.
- **R7 to R9, R11:** these are `checks.md` sections, which I did not run. I read each. They grep a short token or use `[[:space:]]+` with `-z`, so a rewrap won't break them. The absence greps use `grep -c … | grep -qx 0`. Each should fail against the old text.
- **R10:** `SKILL.md` is untouched, and the existing budget and rule tests still apply.
- **The run:** the gate record `build/round-1.gate.md` says `Verdict: PASS`, exit 0, command `./check.sh --round --remote`, scope round. I ran no tests myself.
- **FINDING:** `scripts/trackers/github.py` also drops `AttributeError` from an `except` in the pull request read, around line 785 of the new file. That is outside this spec, and no test I read covers it.
- NIT: skills/setup/drafts.md:97: the Step 2 `pr_defaults` line now runs well past the file's wrap width, because the new wording was appended to the line {style S low}
- NIT: scripts/trackers/github.py:785: `AttributeError` is dropped from the `except` of `proposal(ref)`, a change no requirement names; revert it or say why {robustness S med}
