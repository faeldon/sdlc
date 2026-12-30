---
id: 714
slug: pr-landings-run-the-suite-once
tier: 2
impact: none
stage: shipped
created: 2026-12-30
opened: 2026-12-30T10:29Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-39
depends_on:
serves: none
origin: self
---

# 714 — This repo's pull-request landings run the suite once, in CI

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A factory landing by pull request in this repo runs the whole suite three times for one change. The
train gates the tip with `./check.sh --remote`, on the private gate mirror: 574, 468 and 416 seconds
for 705, 706 and 708, in Actions minutes that a private repo pays for. CI then runs the suite on the
pull request (`.github/workflows/check.yml`, its `linux` and `windows` jobs), which `main`'s ruleset
already requires before GitHub merges it. Once it is merged, CI runs it again on `main`, about 17
minutes more. For 708 that third run tested exactly the files the pull request had: the two commits
have the same git tree. 708 added the keys that let a pull request's checks be a landing's gate
(`[git] pr_checks`, `[commands] pr_rest`), and this repo sets neither.

## Outcome

A factory landing by pull request here runs the suite once, on the pull request. `.sdlc/config.toml`
names `linux` and `windows` in `[git] pr_checks`, and its `[commands] pr_rest` runs the two `claude
plugin validate --strict` calls, the part of the gate CI can't run, so the train starts no run on
the mirror for a pull-request landing. On a push to `main` that a merged pull request made,
`check.yml` skips the suite when both checks succeeded on that pull request's head and its tree is
the pushed commit's. Every other push runs the suite in full: any other branch, a direct landing, a
publish, a merge whose tree differs because `main` had moved, and any push the lookup couldn't
settle. A pull request's own checks are never skipped. A direct landing's local gate is unchanged.

## Adds or removes

Adds two values to this repo's config and one condition to its workflow, and removes two of the
three suite runs a pull-request landing makes. Removing the push trigger on `main` instead would be
simpler, but a direct landing, a publish and a merge onto a `main` that had moved would then never
be tested on Linux and Windows. No key or behaviour of the plugin's changes, so no host sees this.

## Affected

- **Area:** this repo's own landing gate and CI
- **Files & components:** `.sdlc/config.toml` (`[git]`, `[commands]`), `.github/workflows/check.yml`,
  a small script or test support for the lookup's decision, `tests/test_ci.py`, `.sdlc/SDLC.md` and
  `docs/CONTRIBUTING.md` where they say what gates a landing and when CI runs
- **Downstream:** every later pull-request landing in this repo, and what `sdlc.py status` and a
  landing read as CI on `main`. No host.
- **Contracts:** the workflow's read-only token and pinned actions (`tests/test_ci.py`); nothing
  about a workspace or the mirror's name in a committed file (`tests/test_nothing_local.py`)

## Constraints

- A required check that GitHub reports as skipped counts as passed, for GitHub and for the plugin
  (`PR_PASSED`). So no fault or condition may skip `linux` or `windows` on a pull request's branch.
- The lookup fails towards running the suite, never towards skipping it.
- The workflow's token gains read scopes at most, and every action stays pinned to a commit.
- The plugin edits no ruleset, and this change needs none edited.
- CI on `main` must still read as `green` after a skip, not `unknown` (`ci_state()`).

## Open questions

- ~~Where does the lookup run: a job of its own that `linux` and `windows` wait for, or a first step
  inside each? What keeps a failed lookup from skipping them?~~ Resolved: a job of its own, `scope`,
  only on a push to the base branch; the test jobs skip only on its positive `true` (spec R3, R4)
- ~~Is the decision a script the suite can test, or a condition in the workflow's YAML?~~ Resolved: a
  script, `tests/ci_skip.py`, with a pure `decide()` (spec R5 to R8)
- ~~Which read scopes does the lookup need beside `contents: read`?~~ Resolved: `pull-requests: read`
  and `checks: read`, on that job alone (spec R3)
- ~~Should `pr_rest` hold more than the two validates, such as the static tests, which take about two
  seconds and would stop a red tip before its pull request opens?~~ Resolved: no, the two validates
  alone (spec R2)
