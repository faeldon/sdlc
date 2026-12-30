VERDICT: PASS

## Notes

**Trust boundaries reviewed:**
- **GitHub's API responses into `tests/ci_skip.py`.** The fields read are the pull request list, the trees and the check runs.
- **The pushed commit's config and code, run by the `scope` job.**
- **The `scope` output, which the `linux` and `windows` jobs read in their `if:`.**
- **This repo's landing gate moving from the mirror's `land_remote` to the pull request's checks plus `pr_rest`.**

**STRIDE, briefly:**
- **Spoofing a passed check.** Check runs are counted only when the `github-actions` app made them. Any one of them that didn't succeed blocks the skip, because the code tests `any` against `success`. So a stray job named `linux` in another workflow can't hide a failed real one. A pull request that renamed or replaced `check.yml`'s jobs could still satisfy a skip. But it could satisfy `main`'s ruleset the same way, and after merging, its own `check.yml` and `pr_checks` decide what runs on `main` anyway. That gives no access beyond what merging already grants, and `.github/workflows/` and now `tests/ci_skip.py` both get the deep review.
- **Tampering or skipping on a pull request's branch.** Neither test job can be skipped there. Each job's own `if:` repeats the push-to-base test, so whatever `scope` outputs, it can't skip a required check on a branch. That matters because GitHub counts a skipped check as passed.
- **Repudiation.** The `why` line names the pull request, the head, the shared tree and the passed checks, so each skip is traceable in the log.
- **Information disclosure.** `GH_TOKEN` reaches the step only through `env:` and is never printed. Checkout uses `persist-credentials: false`. No step names a `secrets.` value, and the error text is gh's stderr cut to 200 characters.
- **Denial of service.** Every failure leads to running the suite:
  - an exception, a missing field, or a non-zero exit from gh;
  - a missing `tomllib` (it fails at import, before the `try`; the step goes red, `continue-on-error` keeps the run from going red, the output stays unset, and the suite runs);
  - more than 100 check runs, or a pull request list that lags after the merge.

  Each gh call has a 60-second timeout.
- **Elevation of privilege.** The workflow-level `permissions` stay `contents: read`. Only `scope` adds `pull-requests: read` and `checks: read`, and both are read-only. The workflow has no `pull_request_target` trigger and no write scope.

**Injection.** The `run:` line is a fixed string. Context values arrive only through `env:`. `gh` is run from an argument list with no shell, and its paths are built from `GITHUB_REPOSITORY`, `GITHUB_SHA` and a head SHA that GitHub supplied. The `GITHUB_OUTPUT` line is a fixed `skip=true` or `skip=false`.

**Landing gate.** `pr_rest` is a fixed string read from the base branch's config, so the change can't loosen its own gate. Moving from `land_remote` to the pull request's checks adds no exposure. A change could already make the gate weaker by editing `check.sh`, and it can now do the same through `check.yml`; both files are on the `sensitive` list.

**Low / Info:**
- **Low.** The printed `why` contains exception text taken from gh's stderr. If that text ever held a newline followed by `::`, the runner would read the rest as a workflow command. The text comes from GitHub, not from an attacker, so this is theoretical. Replacing newlines in `why` before printing would close it.
- **Info.** R9 makes a run that concluded `skipped` read as `green`. That is the intended result, and the test row pins it.

- NIT: tests/ci_skip.py:109: replace newlines in `why` before printing, so a stderr or exception message can't start a line the runner reads as a workflow command {robustness S low}

**What's done well:**
- The skip needs a positive `true`, and the push-to-base condition is checked twice.
- The tree match plus `merge_commit_sha == sha` and `head != sha` ties a skip to exactly the tested files.
- The token is scoped to the one job.
- The decision is a pure function, tested with a stand-in reader.

**What I checked and ran:**
- I read the intent, the spec, the `check.yml` diff, the config diff, `tests/ci_skip.py` and the gate record: GATE PASS, `Scope: round`.
- I searched the change, the helper and the workflow for home paths, repository URLs and token patterns, and found none.
- I ran `uv run --group dev pytest -q tests/test_ci.py tests/test_base_ci.py`: 50 passed.
- No `decisions.md` exists for this change.
