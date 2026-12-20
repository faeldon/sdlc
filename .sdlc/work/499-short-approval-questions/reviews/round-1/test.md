VERDICT: PASS

Every requirement from R1 to R9 has a test or check that fails without the change.

- R1: `test_the_details_are_todays_text_up_to_its_answers` runs on all 21 forms and asserts `details == long.rpartition(" (")[0]`. The old golden tests moved to `details`. `test_start_gives_the_three_keys` and `test_an_upgraded_run_through_start` go through `start` itself, and the first also covers the refusal case where all three keys are None.
- R2: `_parts()` fails on any line that is not an opening line, a `⚠ ` line, `Also, typed:` or the last line. It also asserts `metrics._ends_with_question()`.
- R3: two tests. One builds a fixture base with check, `round_check`, sensitive, `[ui]`, GitHub ids and `worktree_setup` through `start`. The other is the Tier 2 seed. Both check the excluded terms and the 70-word limit. The build test also asserts the same terms are still in `details`, so it can't pass on an empty question.
- R4: `FACTS` has one test per fact. Separate tests cover a seed's ids, GitHub issue, nits beyond the group and setup command, and a landing's signals and cases ceiling.
- R5: the test is parametrized over every form and asserts all four points. A second test pins the exact answer lists for the five cases the spec names.
- R6: the build and land span tests are in `tests/test_metrics.py`, in the diff.
- R7: `test_the_seeds_shown_names_its_inputs_never_its_question` asserts the exact `shown` keys and that no text of the question or details is hashed.
- R8 and R9: both are `checks.md` sections. Each greps with `tr -s` squeezing the file first, so a rewrap can't break it. They only change the tree when someone reverts the skill, README or AGENTS wording, so they belong in `checks.md` and not in the suite. They are not run here. I confirmed only that the `It writes nothing and approves nothing.` phrase is present in both skills.

## Notes
- The gate record `build/round-1.gate.md` is PASS (`./check.sh --round`, exit 0, 387.7 s, `Scope: round`). The 80 lines it kept are only `claude plugin validate` output, so it shows no test count.
- I ran `uv run --group dev pytest -q tests/test_short_questions.py -n 2`, which gave 89 passed. I also tried the same command on `tests/test_metrics.py`, but that call failed because `timeout` doesn't exist on this shell, so I did not run the metrics tests myself. I did not run the whole suite.
- `checks.md`: I expect both sections to exit 0 against the tree as it stands. Neither can fail unless someone reverts the wording.
- `tests/test_short_questions.py` builds the forms from `start`-shaped dicts as well as through `start`. The mix is fine, because the long builder and the short builder read the same dict.
- NIT: tests/test_short_questions.py:154: the R1 clause check splits on `, `, `; ` and `: `, then tests each piece against `details`. That is weaker than the exact-equality assertion on the line above it. {tests S low}
