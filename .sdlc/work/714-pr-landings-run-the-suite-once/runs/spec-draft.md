---
id: 714
slug: pr-landings-run-the-suite-once
kind: spec
created: 2026-12-30
updated: 2026-12-30
---

# 714 — This repo's pull-request landings run the suite once, in CI · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. R1. `.sdlc/config.toml` sets `[git] pr_checks = ["linux", "windows"]`, and those names are exactly the `check.yml` jobs that run the suite (the jobs that `needs: scope`, R4). `test_pr_checks_name_the_suite_jobs` (`tests/test_ci.py`) fails if a job is renamed, added or dropped on one side and not the other.
2. R2. `.sdlc/config.toml` sets `[commands] pr_rest = "claude plugin validate --strict . && claude plugin validate --strict plugins/factory"`, the part of `./check.sh` that no runner can run. `sdlc.py config` resolves both keys, with no warning about `pr_checks` or `pr_rest`. Check: the `checks.md` section `## The base names the pull-request gate`.
3. R3. `check.yml` gains a job `scope`:
   - Its job-level `if:` lets it run only on a `push` event whose ref is `refs/heads/` plus `github.event.repository.default_branch`.
   - It has `continue-on-error: true`, so a failure in it never turns the workflow run red.
   - Its job-level `permissions` are exactly `contents: read`, `pull-requests: read` and `checks: read`, and the workflow-level `permissions` stay `contents: read` alone.
   - It runs `actions/checkout` at the commit `check.yml` already pins it to, with `persist-credentials: false`, then `python3 tests/ci_skip.py`.
   - Every value from GitHub's context reaches the script through `env:`, never written into a `run:` line, and no step names a `secrets.` value.

   `test_the_scope_job_reads_and_never_fails_the_run` (`tests/test_ci.py`, which parses the workflow with PyYAML) fails if any of these is missing. The existing `test_every_action_is_pinned_to_a_commit` and `test_each_action_is_pinned_to_one_commit_across_the_workflows` still pass.
4. R4. `linux` and `windows` each have `needs: scope` and this `if:`: `${{ !cancelled() && !(github.event_name == 'push' && github.ref == format('refs/heads/{0}', github.event.repository.default_branch) && needs.scope.outputs.skip == 'true') }}`. So a test job is skipped only when all three hold: it is a push, the push is to the base branch, and `scope` positively said `true`. A failed, skipped or silent `scope` runs them on every branch. No step inside either job reads `needs.scope`. `test_a_suite_job_skips_only_on_a_matched_push_to_the_base` fails if the expression is changed, or if `needs.scope` appears anywhere else in those jobs.
5. R5. `tests/ci_skip.py` holds a pure `decide()`. It returns `(skip, why)` from the facts passed in, and returns `skip` true only when every one of these holds:
   - the event is `push` and the ref is the base branch;
   - the checked-out `.sdlc/config.toml` names a non-empty `[git] pr_checks` list of strings;
   - GitHub lists a pull request for the pushed commit that is merged (`merged_at` set), whose base is the base branch, and whose `merge_commit_sha` is the pushed commit;
   - that pull request's head commit is not the pushed commit (a direct landing pushes the head itself);
   - the head commit's tree is the pushed commit's tree;
   - on the head, every name in `pr_checks` has at least one check run by the `github-actions` app, and each such run is `completed` with conclusion `success`. `skipped`, `neutral`, pending, missing and failed all count as not passed.

   `test_decide_skips_only_a_tested_merge` covers the full match, which skips, and one case for each condition left out, each of which runs. One of them is a release pull request (`sdlc-release` head), which is matched like any other.
6. R6. Off a push to the base branch (another branch, a `workflow_dispatch`, a tag), `decide()` says run without any read of GitHub. `test_off_the_base_push_nothing_is_read` fails if the reader stand-in is called.
7. R7. The script's `main()` turns any failure into `skip=false` and exits 0. That covers a `gh api` call that exits non-zero or prints JSON it can't use, a field that is missing, a config that won't parse, and an exception. `test_a_failed_lookup_runs_the_suite` drives each one through a stand-in reader and fails if it sees `skip=true` or a non-zero exit.
8. R8. `main()` writes exactly one `skip=true` or `skip=false` line to the file `GITHUB_OUTPUT` names, written with `newline="\n"`, and prints one line saying why. On a skip, that line names the pull request's number, the shared tree and the passed checks; otherwise it names the first condition that failed. `test_the_scope_step_writes_one_output_line` fails otherwise.
9. R9. A workflow run that completed with conclusion `skipped` reads as `green` in `ci_state()`, as `success` does today. A row added to `test_ci_state_classifies_runs` (`tests/test_base_ci.py`) fails if `skipped` is ever added to `CI_RED`.
10. R10. `[review] sensitive` in `.sdlc/config.toml` names `tests/ci_skip.py`, next to `tests/remote_gate.py`, since it decides whether CI tests a commit. Check: the `checks.md` section `## The skip decision gets the deep review`.
11. R11. The docs say what a landing is now gated by:
    - `.sdlc/SDLC.md` (*The gate and the slow gate*): a landing by pull request is gated by `linux` and `windows` on its pull request plus `pr_rest` at the tip, with no mirror run. `land_remote` and `check` gate a direct landing.
    - `docs/CONTRIBUTING.md` (the `check.yml` paragraph): `check.yml` skips its suite on a push to `main` that GitHub's merge of a tested pull request made with the same tree, and runs it on every other push.
    - The `land_remote` comment in `.sdlc/config.toml` says it is a direct landing's gate.

    Check: the `checks.md` section `## The docs name the pull-request gate`.

## Design

**What runs, before and after.** A factory landing through a pull request runs the suite three times today:
1. the mirror's `./check.sh --remote` at the train's tip;
2. `linux` and `windows` on the change's branch push, which are the pull request's checks and which `main`'s ruleset requires;
3. the same two again on the push GitHub's merge makes to `main`.

R1 and R2 turn on what 708 built: the tip runs the leak scan and `pr_rest` (`landing.gate_checks()` / `pr_gated()`, `Scope: pr_rest`), and never `land_remote`. That removes run 1. R3–R8 remove run 3 when it would test exactly the tree run 2 already passed.

**The base branch decides.** `pr_checks` and `pr_rest` are read from the base branch (`landing.gate_checks()` reads `git show <base>:.sdlc/config.toml`; `_base_command()` reads `pr_rest` the same way). So this change still lands the old way, through `land_remote`, and the next pull-request landing is the first to use the new gate. `pr_rest` runs through `_sh()` (`sh -c`), so the `&&` chain needs no new `check.sh` mode.

**The `scope` job.** It runs only on a push to the base branch, checked by its own `if:`, so on any other branch it is skipped and reads nothing. `linux` and `windows` wait for it through `needs: scope`. Their `if:` starts with `!cancelled()`, which stops a skipped or failed `scope` from skipping them the way a failed `needs` otherwise would. Their `if:` also repeats the push-to-base test itself, so nothing `scope` prints can skip a job on a pull request's branch. That matters because GitHub, and the plugin's `PR_PASSED`, count a skipped required check as passed. `continue-on-error: true` keeps a crashing lookup from turning `main`'s CI red: the step's output is then unset, and the suite runs. On a matched push the workflow run still exists and concludes `success` (`scope` succeeded, the other two were skipped), so `ci_state()` reads it `green`, not `unknown`. R9 also pins `skipped` as green in case GitHub reports the whole run that way.

**`tests/ci_skip.py`.** It sits next to this repo's other gate helpers (`remote_gate.py`, `failed_gate.py`) and is stdlib only, so the job runs `python3` with no `uv` install. Ubuntu's runner has Python 3.12 and `gh`.
- **Inputs:** `GITHUB_EVENT_NAME`, `GITHUB_REF`, `GITHUB_SHA` and `GITHUB_REPOSITORY` from the runner, plus `DEFAULT_BRANCH` and `GH_TOKEN` (`${{ github.token }}`) through `env:`.
- **Reads, in order, stopping at the first that fails a condition:**
  1. `pr_checks` from the checked-out config (`tomllib`);
  2. `gh api repos/{repo}/commits/{sha}/pulls`;
  3. `gh api repos/{repo}/commits/{sha}` and `…/commits/{head}` for the two trees;
  4. `gh api "repos/{repo}/commits/{head}/check-runs?filter=latest&per_page=100"`.
- **Every subprocess:** an argument list, never a shell, with `encoding="utf-8"`.
- **Structure:** `decide()` is pure over those facts. `main()` gathers them through a reader it is given (the real `gh`, or a test's stand-in) and wraps everything in one `try`, whose every exit writes `skip=false`.

**Why each condition.** The tree match is what proves the pushed files were tested together. When `main` moved before the merge, the trees differ and the suite runs. `merge_commit_sha == pushed` ties the push to the merge GitHub made, not to some later push that merely contains the commit. `head != pushed` holds back a direct landing: GitHub's rebase merge always writes new commits, while a direct landing pushes the branch's own commit, which GitHub may then mark as the pull request's merge. A check concluded `skipped` never counts as passed here, even though GitHub counts it as one. A release or retrospective that lands through a pull request matches like any change. `/sdlc:publish` and a direct landing push without a merge and run the suite.

**Accepted costs.** A red suite now shows on the pull request rather than before it opens, and the train patches it there (708's `Scope: pr` FAIL). These landings wait while GitHub Actions is down, but a direct landing still works. If GitHub's list of pull requests for a commit lags right after the merge, the answer is empty and the suite runs. That costs minutes and is never unsafe.

**Tests.** The new tests go in `tests/test_ci.py`, which is already `portable` and parses nothing platform-bound. They load `tests/ci_skip.py` by path, as the tests load the other helpers.

## Contracts touched

- **Pinned actions, one pin per action across workflows** (`tests/test_ci.py`). `scope` uses `actions/checkout` at the same SHA and `# v7.0.1` comment as the other jobs, and adds no other action.
- **The token reads and nothing more** (the `check.yml` header). Only `scope` gains `pull-requests: read` and `checks: read`, at job level. The workflow-level default stays `contents: read`, nothing writes, and no secret is named.
- **Nothing about a project or a workspace** (`tests/test_nothing_local.py`). No committed file names the gate mirror or a home path. The repo's own name comes from `GITHUB_REPOSITORY` at run time, never written in.
- **`main` is the base branch, not a literal.** The workflow compares against `github.event.repository.default_branch`, and the helper makes no git call.
- **The scripts run on Windows.** The helper's `subprocess.run` calls name `encoding="utf-8"` and never `shell=True`. The output file is written with `newline="\n"`. Its tests are `portable`.
- **Only the named steps push.** Nothing here pushes. The workflow comments and uploads nothing.
- **Mechanism vs. policy.** No plugin key, default, template or guide changes. This is this repo's own config and CI, so no host sees it, and `sdlc.py drift` stays clean.
- **`[review] sensitive`.** `.github/workflows/` is already on the list, and R10 adds the helper. The list is read from the base branch, so this change gets the deep review it already would.
- **The ruleset.** Unchanged. It already requires `linux` and `windows`, which is what `pr-check`'s `required checks` reads.

No invariant needs to change.

## Alternatives rejected

- **Drop the push trigger on `main` (the subtraction).** It's simpler, but a direct landing, a publish and a merge onto a `main` that had moved would never be tested on Linux and Windows.
- **Leave the workflow untriggered on a matched push** (for example, a `paths` or branch filter). `ci_state()` reads a commit with no workflow run as `unknown`, not `green`, and a filter can't see the pull request.
- **Match on the pull request alone, without the tree.** When `main` moved, the merged files were never tested together.
- **The lookup as a step inside each job.** The Windows runner would start anyway, the lookup would run twice, and the jobs would show `success` after testing nothing. A separate job that only a positive `true` honours is cheaper and clearer.
- **The decision written in the workflow's YAML, or with `actions/github-script`.** It can't be tested in this suite, and github-script is one more action to pin and trust.
- **`always()` in place of `!cancelled()`.** It would start the test jobs on a cancelled run.
- **Compare trees through git in the checkout.** That needs the pull request's head fetched. The API gives both trees in two reads.
- **Keep the mirror's landing run and skip only CI on `main`, or the reverse.** The person decided the suite runs once, on the pull request, and the mirror's run is the one that costs.

## Verification

Unattended:
- `./check.sh` passes, including `tests/test_ci.py` (R1, R3–R8) and `tests/test_base_ci.py` (R9).
- `uv run --group dev pytest -q tests/test_ci.py tests/test_base_ci.py` shows the new tests passing.
- `uv run --group dev pytest -q -m portable tests/test_ci.py` passes too, as CI's Windows job runs it.
- `factory.py accept` passes the three `checks.md` sections (R2, R10, R11).
- `uv run --quiet --script scripts/sdlc.py config` shows `git.pr_checks: ["linux", "windows"]` and the `pr_rest` chain, with neither in `warnings`.

The person's checks, which can't run unattended here:
- **This change's own merge to `main`.** This is the first live run of the new workflow. In its run, `scope` concludes success and prints `skip=true` naming the pull request and tree, `linux` and `windows` show as skipped, and `sdlc.py status` reads CI on `main` as `green`. If it prints `skip=false`, the line names the condition that failed. Check that before trusting the rule.
- **The first pull-request landing after this one.** `factory.py pr-check` shows `required checks: met`. The tip's gate record says `Scope: pr_rest`, with no `Remote:` line and no run on the mirror. The change lands `gate=pr`. The push to `main` skips as above. This also covers 708's step of a real landing recorded `gate=pr`. 708's deliberately red check stays its own step.
- **A direct landing (`yes, land it directly`) or `/sdlc:publish` afterwards.** `linux` and `windows` run in full on `main`.

