---
id: 797
slug: own-fork-pull-request-waits-on-review
tier: 1
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-31T12:13Z
updated: 2026-12-31
shipped: 2026-12-31
idea: 2026-12-31-59
depends_on:
serves: [O3]
origin: self
---

# 797 — Status no longer tells a person to review their own fork's pull request

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

In a repo that lands through pull requests, `status` lists the open ones no change owns, each with its
next step (784). `_unowned_step()` in `scripts/sdlc.py` gives every unapproved one from a fork the step
`/sdlc:review-pr N`, whoever opened it. That command refuses the person's own ("#N is your own").

So a person who works from a fork is told to run something that always fails, and `status`, the board
and triage count it as theirs to do (`2026-12-31-59`).

784 left this because asking GitHub who is signed in (`gh api user`) is one more request. `gh` also
keeps the login on this machine, where reading it costs no request.

## Outcome

- The person's own unapproved pull request from a fork says `waits on review`, names no command and
  isn't counted as theirs to do, in `status`, on the board and in `sdlc.py intake`.
- Anyone else's from a fork still says `/sdlc:review-pr N`.
- When the login can't be told for certain, the step is today's. That covers a token in the environment,
  no login kept, or `gh` failing.
- GitHub is asked nothing more than before.
- **Moves O3:** a person working from a fork is no longer stopped by a step that can't succeed.

## Adds or removes

It adds one optional fact to a listed pull request, whether it is the person's own, and one case to the
step's rule. Letting `/sdlc:review-pr` take the person's own wouldn't do: GitHub refuses an approval from
its author.

## Affected

- **Area:** the pull requests no change owns, in `status`, the board and `intake`.
- **Files & components:** `scripts/trackers/github.py` (`open_proposals()`), `scripts/sdlc.py`
  (`unowned_proposals()`, `_unowned_step()`), `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` (*Writing a
  tracker*), `tests/fake_gh.py`, `tests/test_pr_reading.py`.
- **Downstream:** a host with `[git] land = "pr"` whose person works from a fork. A tracker that doesn't
  give the new fact still works.
- **Contracts:** `AGENTS.md`, *Trackers*: core never calls `gh`, and a tracker's new key is optional.

## Constraints

- No new request to GitHub, and no new prompt.
- An unknown login is never read as "not theirs" or as "theirs": the listing says it is unknown.
- `unowned_proposals()` and `_unowned_step()` stay pure: no git, no tracker.
- Only the step before approval changes. The person's own fork, once approved, keeps `merge it on
  GitHub` and `update its branch on GitHub`, and one that is stopped still `waits on its author`.
- A pull request in the repo itself is as it is today, the person's own included.

## Open questions

None.

## Approach

- **The tracker.** `open_proposals()` gives each fork's pull request that isn't a bot's a `mine`: true,
  false, or left out when unknown. It reads the login with `gh config get user --host <host>`, the host
  taken from the pull request's own link, since `gh config get user` with no host finds nothing. It runs
  at most once a listing, inside the time the listing has left, and only when a person's fork is listed.
  Logins are compared without case.
- **When it is unknown.** A token in the environment that `gh` would use for that host (`GH_TOKEN` or
  `GITHUB_TOKEN`, and `GH_ENTERPRISE_TOKEN` or `GITHUB_ENTERPRISE_TOKEN` for a server of the host's own)
  may be another account's, so no login is read. A failed, slow or empty read is unknown too, and never
  fails the listing.
- **The step.** `_unowned_step()` takes `mine` from the entry, and before approval gives `waits on
  review`, with no command and not the person's. A listing cached before this change has no `mine`, and
  reads as unknown.
- **Tests and docs.** Tests cover the person's own, someone else's, each unknown case, a login differing
  only in case, and that `gh` is asked nothing new of GitHub. `docs/REFERENCE.md` and the tracker's
  interface in `docs/CONTRIBUTING.md` say it.
