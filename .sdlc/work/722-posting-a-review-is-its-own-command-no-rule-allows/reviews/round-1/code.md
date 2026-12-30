VERDICT: PASS

I found nothing that needs a rework. I did not run any tests myself. The round gate record, `build/round-1.gate.md`, shows `GATE: PASS` for `./check.sh --round --remote`.

I walked R1–R11 against the diff:
- **R1, R2:** `cli_post_review` calls `review_post()` unchanged. A missing `--key` is refused, and `post-review ../../x` exits 2 in `test_post_review_takes_a_number_never_a_path`.
- **R3:** `--post` and `--key` are gone from `review-pr`. `test_the_old_post_flag_posts_nothing` checks that the old call exits 2, sends nothing and writes no record.
- **R4:** `test_no_skill_grants_the_post` runs over every skill. It also checks `post-review` is in `COMMANDS` and in none of `READ_ONLY`, `ALLOW_RULES` or `ASK_RULES`.
- **R5, R6:** Step 4 names the post only after the WAIT heading, in prose, and says a refused prompt is a no. `checks.md` covers R6.
- **R7, R8:** REFERENCE gives the `ask` rule and the mode behaviour. A test covers the rule, and `checks.md` covers the modes.
- **R9, R10, R11:** the docstrings, the retired-name pattern with its fixture, and the PROCESS and FEATURES entries are all updated.

## Notes
- NIT: tests/test_skills.py:559: `assert not any("review-pr" in r for r in sdlc.ALLOW_RULES)` used to end `test_review_pr_posts_only_after_its_wait`. The new test functions were inserted above it, so it now sits at the end of `test_reference_gives_the_ask_rule_for_the_post`. Move it back to its original test. {tests S low}
- Done well: the old call fails with an argparse exit 2 and posts nothing, with no shim to retire. The prose-only post command follows the `words.md` and `cases.md` precedent, so it needs no rule.
- Commands run: none. I read the diff, `checks.md` and the gate record.
