---
id: 706
slug: ci-register-test-stays-off-github
tier: 1
impact: none
stage: shipped
created: 2026-12-30
opened: 2026-12-30T07:23Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-32
depends_on:
serves: none
origin: self
fixes: [2026-12-30-32]
---

# 706 — The test of this repo's register stays off GitHub, so CI is green again

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`tests/test_nits.py::test_this_repos_register_reads_clean` reads this repo's own register through
`sdlc.nit_entries(ROOT)`. Since the register moved to GitHub issues on 2026-12-30 (`[register]
backend = "issues"`), that read calls `gh`. The `check` workflow's `linux` job gives `gh` no
`GH_TOKEN`, so the test fails with "GitHub couldn't be read", and every push since the move shows a
red check (bug 2026-12-30-32). It passes on a machine where `gh` is signed in, so the local gate
never saw it. With this repo about to land through pull requests, a check that is always red hides
the failures that matter.

## Outcome

The `check` workflow's `linux` job passes on this change's branch and on the base branch after it
lands. No test in the suite reaches GitHub to read this repo's register: the suite passes with
`gh` signed out, or absent from `PATH`. Where the register is a file, the test still fails on an
entry that doesn't read clean.

## Adds or removes

It changes one test so it checks this repo's register only where the register is a file in the
checkout, and reaches no network where it is on GitHub issues. Giving the job a token instead was
turned down: it would make the suite depend on GitHub being up and on the issues' text at that
moment, and put a token in a job that runs on every pushed branch. It adds no rule and no script
change.

## Affected

- **Area:** the plugin's own tests.
- **Files & components:** `tests/test_nits.py`. Not `.github/workflows/check.yml`.
- **Downstream:** CI on every branch of this repo. No host: hosts don't run this test.
- **Contracts:** AGENTS.md, *The register*: the register is read through `register_of()`'s backend;
  the test must not go round it to a file that no longer exists. *Nothing about a project or a
  workspace* (`tests/test_nothing_local.py`) still holds.

## Constraints

- No test is deleted for being red: what it proved for a file register is still proved.
- The workflow keeps `permissions: contents: read` and gains no token or secret.
- The fix works on Linux and Windows runners alike, and with `gh` not installed.

## Open questions

- None.

## Approach

In `tests/test_nits.py`, make `test_this_repos_register_reads_clean` read the register's backend
from this repo's config first. With a file register it runs as now. With the register on GitHub
issues it reads nothing from GitHub: it skips with a reason saying entries are checked when they
are filed (`inbox-commit`'s `entry_problems()`), or asserts only what can be read offline. Look for
any other test that reads this repo's live register the same way and treat it alike. Prove it by
running the test with `gh` off `PATH` and `GH_TOKEN` unset.
