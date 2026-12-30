VERDICT: PASS

I found no changes needed. Every requirement has a test or check that would fail without it. The gate record `build/round-1.gate.md` reads `GATE: PASS` (Scope: round, exit 0). It gives no test count, so I ran `uv run --group dev pytest tests/test_ci.py -q` myself: 16 passed.

- R1: `test_pr_checks_name_the_suite_jobs` compares `pr_checks` against the jobs that have `needs: scope`. It fails if a job is renamed, added or dropped on one side only.
- R2: the `## The base names the pull-request gate` check greps both config lines exactly. The claim that `sdlc.py config` gives no warning is not asserted anywhere. The drift and config tests would catch a misplaced key. I count this as a nit.
- R3: `test_the_scope_job_reads_and_never_fails_the_run` covers each point of R3, and the existing pin tests still apply.
  - **`if:` and permissions:** the job-level `if:`, the job `permissions` and the workflow-level `permissions` are asserted exactly.
  - **`continue-on-error` and checkout:** `continue-on-error`, the checkout pin and `persist-credentials: false` are asserted.
  - **Script input:** the `run:` line has no `${{`, `env:` carries `DEFAULT_BRANCH` and `GH_TOKEN`, and no `secrets.` appears.
- R4: `test_a_suite_job_skips_only_on_a_matched_push_to_the_base` is parametrized over both jobs. It pins the exact `if:` string and asserts that `needs.scope` appears nowhere else in the job.
- R5: `test_decide_skips_only_a_tested_merge` covers the full match and a release pull request, which skip. It also covers 16 cases that each run, one per condition left out. The cases include a check skipped, neutral, pending, missing, from another app, and a failed run beside a passed one.
- R6: `test_off_the_base_push_nothing_is_read` is parametrized over a feature branch, `workflow_dispatch`, a tag and `main-old`. Its reader raises if it is called.
- R7: `test_a_failed_lookup_runs_the_suite` drives gh exit 1, non-JSON output, an error object, a missing field, a pull request list that isn't a list, a config that won't parse and a raising reader. Each gives `skip=false` and exit 0. It also checks that the real `gh_read` path gives `skip=true` on good answers, so the test can fail.
- R8: `test_the_scope_step_writes_one_output_line` checks that exactly one `skip=` line is written. It checks the skip line names the pull request, the tree and the checks, and the run line names the failed condition.
- R9: the `skipped`→`green` row in `test_ci_state_classifies_runs` fails if `skipped` is added to `CI_RED`.
- R10 and R11: the checks sections cover both. R11's checks use whitespace-tolerant `grep -z`, so a rewrap won't break them.

## Notes
- NIT: .sdlc/work/714-pr-landings-run-the-suite-once/checks.md: R2's "no warning from `sdlc.py config`" is covered only by grepping the config lines, not by running `config` {tests S low}
- Checks, what I expect of each (I did not run them):
  - **`The base names the pull-request gate`:** should pass. All three greps are line-exact, and the third guards against a duplicate line.
  - **`The skip decision gets the deep review`:** should pass.
  - **`The docs name the pull-request gate`:** should pass if the doc phrasing matches. The tree is left unchanged.
- Test run: `uv run --group dev pytest tests/test_ci.py -q`, 16 passed.
