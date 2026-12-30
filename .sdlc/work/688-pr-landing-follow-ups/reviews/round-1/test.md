VERDICT: PASS

The tests cover every outcome in the intent. The intent is Tier 1, so there are no `R<n>` requirements. I checked each Outcome line and each Approach test against the diff and the builder's evidence record.

## Notes
- **Refusal:** `test_no_train_begins_by_a_person_or_a_batch_in_an_agent_s_session` runs `by` as person or auto, with and without `--way`. It asserts the refusal names the variable, that no `pull-base` ran, and that no train state was written. It also begins the same command with the variable cleared. The builder reports it went red when the check was narrowed to person only.
- **Shared fixture:** the five train test modules use the existing `as_the_person` fixture through `pytestmark`. So the suite passes with `AGENT_SESSION_ENV` set, which the intent requires.
- **Links:**
  - `test_archive.py` covers `check_links` for a check run, a commit status, a passing check and a pending check. It also covers a newline, another scheme, `javascript:`, a link over 500 characters (and one of exactly 500), an empty value, None and an absent field.
  - `pr_check_links` is tested against a head that moved, an unread pull request, a non-dict answer and a check that isn't named.
  - The red-check test asserts the whole `lint: failing, <link>` line for four cases: a check's own link, one without a link, a newline link, and a newline link injected into close's report.
  - A pin test ties landing's `_safe_link` copy to the tracker's rule.
- **Kill test:** `test_a_train_killed_between_the_red_s_two_writes_keeps_the_red` asserts a vouched FAIL, the patch named, no push, no gate run, and no `close` beyond `--check`. The builder reports two of its first breaks left the test green, then found one that turns it red. That is honest, and the test can fail.
- **`unknown`:** it now joins the merge-past-a-named-check parametrization.
- **Reader of agent-written text:** this change adds none. The links come from GitHub through the tracker.
- **Docs:** the *Guarding the gate* paragraph in `docs/REFERENCE.md` has no test. It is prose, so no test is needed.
- **Gate:** `build/round-1.gate.md` is `GATE: PASS`, with `Scope: round`. I did not run the suite myself.
- **Run:** `pytest -n 1 tests/test_land_pr.py tests/test_land_direct_train.py -k "killed_between or red_check_puts or merge_past_a_named or agent_s_session"` gave 12 passed.
- **`checks.md`:** the change has none, so there is nothing to review there.
