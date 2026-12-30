I've built 714 and left it uncommitted. The full gate passed (run through the factory's `check`), and all three acceptance checks pass. I raised no decisions.

## What was built

- **Config (R1, R2, R10):** `.sdlc/config.toml` now has `[git] pr_checks = ["linux", "windows"]` and `[commands] pr_rest`, which runs the two `claude plugin validate --strict` calls. `tests/ci_skip.py` is added to `[review] sensitive`. The `land_remote` comment now says it gates a direct landing.
- **Workflow (R3, R4):** `check.yml` has a new `scope` job:
  - it runs only on a push to the default branch;
  - it has `continue-on-error: true`;
  - its job-level permissions are `contents`, `pull-requests` and `checks`, all read; the workflow's default stays `contents: read`;
  - it checks out at the existing pin with `persist-credentials: false`, then runs `python3 tests/ci_skip.py`, with `DEFAULT_BRANCH` and `GH_TOKEN` passed through `env:`.

  `linux` and `windows` now wait on `scope` (`needs: scope`) and carry the exact `if:` from the spec. I updated the header comments to match.
- **The decision (R5–R8):** `tests/ci_skip.py` uses the standard library only.
  - `decide()` reads GitHub only through a reader passed to it, and only once the push is to the base branch.
  - It checks the conditions in the spec's order, and a missing field raises rather than counting as a match.
  - `main()` turns any failure into `skip=false` and exits 0. It writes one `skip=` line to `GITHUB_OUTPUT` and prints one line saying why.
  - Run with nothing set, it printed `skip=false: the lookup failed, so the suite runs: KeyError: 'GITHUB_SHA'` and exited 0. On a branch push it printed `not a push to the base branch` and wrote `skip=false`.
- **R9:** a row in `test_ci_state_classifies_runs` that reads `skipped` as `green`.
- **Docs (R11):** the gate paragraph in `.sdlc/SDLC.md` (rewrapped), and three places in `docs/CONTRIBUTING.md`: the command list, the landing-gate sentence and the `check.yml` paragraph.
- **Checks:** `checks.md` has the three sections the spec names: `## The base names the pull-request gate`, `## The skip decision gets the deep review` and `## The docs name the pull-request gate`. They use only `grep`, and the factory's read-only list accepts all three.

## Tests added (`tests/test_ci.py`, already `portable`)

- `test_pr_checks_name_the_suite_jobs` (R1)
- `test_the_scope_job_reads_and_never_fails_the_run` (R3)
- `test_a_suite_job_skips_only_on_a_matched_push_to_the_base[linux|windows]` (R4)
- `test_decide_skips_only_a_tested_merge` (R5): the full match and a release pull request skip; 17 cases with one condition missing each run.
- `test_off_the_base_push_nothing_is_read` (R6): 4 cases.
- `test_a_failed_lookup_runs_the_suite` (R7): a fake `gh` that answers a full match proves real answers are read; then gh exiting 1, output that isn't JSON, a 404 body, wrong shapes, missing fields, a bad config and a raising reader all give `skip=false`.
- `test_the_scope_step_writes_one_output_line` (R8)

## Prove it can fail

Each test was run by name with the code broken, went red on its assertion, then went green once the code was restored:

- **R1:** removing `needs: scope` from `windows` made `test_pr_checks_name_the_suite_jobs` fail, `['linux', 'windows'] == ['linux']`. Setting `pr_checks = ["linux"]` also failed it.
- **R3:** removing `continue-on-error: true` made `test_the_scope_job_reads_and_never_fails_the_run` fail, `None is True`. It first failed on a `KeyError`, so I switched the workflow lookups to `.get()` to make it fail on the assertion.
- **R4:** removing `!cancelled() &&` from `windows`' `if:` made `test_a_suite_job_skips_only_on_a_matched_push_to_the_base[windows]` fail on the string comparison.
- **R5**, three breaks, each failing `test_decide_skips_only_a_tested_merge`:
  - skipping the tree comparison failed it on `another tree`;
  - counting `skipped` as passed failed it on `a check skipped`;
  - removing the `head == sha` guard failed it on `a direct landing`. It first failed on the stand-in's "unexpected read", so I widened the stand-in to answer check runs for any head.
- **R6:** removing the push-to-base guard made `test_off_the_base_push_nothing_is_read` fail on the stand-in's `AssertionError: read repos/o/r/commits/…/pulls`. I had changed the test to pass a valid config, so it is the reader that fails it, not a TOML parse error.
- **R7:** ignoring gh's exit code failed `test_a_failed_lookup_runs_the_suite` with `(0, 'skip=true\n') == (0, 'skip=false\n')`. Turning the `except` into `skip=True` failed it the same way.
- **R8:** removing `#<number>` from the why line made `test_the_scope_step_writes_one_output_line` fail on its `'#7' in …` assertion.
- **R9:** adding `"skipped"` to `CI_RED` in `scripts/trackers/github.py` made the new `test_ci_state_classifies_runs` row fail, `'red' == 'green'`. I restored it, so `scripts/` has no diff.
- **R2, R10, R11** are proved by the `checks.md` sections, so they need no broken run.

## Docs that restate what changed

I ran `git grep -n "check\.yml\|\`linux\`\|pr_rest\b" -- README.md docs/ AGENTS.md .sdlc/SDLC.md .sdlc/REVIEW.md plugins/factory/README.md` and a search for `land_remote|Every landing's gate|every branch push`. Every place that states this repo's landing gate or when CI runs is updated. Left as they are:
- `docs/REFERENCE.md` and `plugins/factory/README.md` describe host-generic keys.
- `AGENTS.md:469` (Windows job) is still true.
- `CONTRIBUTING.md:322` ("CI's `check.yml` is unchanged") is about the remote round gate and still holds.

## Other notes

- **Plan:** I didn't fill in `plan.md`; the scaffold is untouched.
- **Notes:** `notes.md` is empty.
- **Untestable:** nothing. Every requirement has a test or a check.
- **Light review:** I wrote no skip line. The diff touches `.github/workflows/`, a sensitive path, so the full panel runs.
- **After the merge:** the spec's checks for the person all happen after the merge:
  - this change's own merge to `main` should print `skip=true` and leave `linux` and `windows` skipped;
  - the next pull-request landing should be recorded with `Scope: pr_rest` and no mirror run;
  - a later direct landing should run the suite in full.
- **This landing:** `pr_checks` and `pr_rest` are read from the base branch, so this change itself still lands the old way, through `land_remote`.

## Evidence

- `uv run --group dev pytest -q tests/test_ci.py tests/test_base_ci.py`: 50 passed.
- `uv run --group dev pytest -q -m portable tests/test_ci.py`: 16 passed.
- `uv run --group dev pytest -q tests/test_feature_map.py`: 15 passed, after the fix below.
- `uv run --group dev ruff check` and `ruff format --check` on the three Python files: clean.
- `uv run --quiet --script scripts/sdlc.py config`: `git.pr_checks` is `['linux', 'windows']`, `commands.pr_rest` is the validate chain, and `warnings` is `[]`.
- `uv run --quiet --script scripts/sdlc.py accept 714`: all three checks passed. `landing.read_only_command()` returned `None` for each.
- `factory.py check 714`, first run: the remote gate went red on `test_no_doc_uses_a_retired_phrasing`, because my CONTRIBUTING sentence used the retired phrase "own checks". I reworded it.
- `factory.py check 714`, second run: green. The remote pytest passed, and both validates ended `✔ Validation passed`.
- `git status --short` after the proofs: only the intended files are changed, and `scripts/` has no diff.
