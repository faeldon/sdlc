---
id: 682
slug: qualifying-account-lands-directly-under-pr
tier: 2
impact: minor
stage: shipped
created: 2026-12-30
opened: 2026-12-30T00:57Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-6
depends_on:
serves: [O3]
origin: self
---

# 682 — A qualifying account may land directly under land = "pr"

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A repo lands one way for everyone. With `[git] land = "local"`, every close pushes the base
branch; with `"pr"`, every close opens a pull request and waits for GitHub to merge it. A team
that wants both in one repository has no setting for it.

The person's case, from the design discussion of 2026-12-30: owners and senior people land
directly on the base branch, while everyone else goes through pull requests so a senior person
reviews them; and an owner can still choose a pull request for a change they want reviewed.
They ruled out a third `land` value: the mix belongs inside `pr`, and a GitHub ruleset stays
optional configuration, never required.

Today's code offers nothing to build that from:

- Close picks its route from the base branch's `land` alone (`closing._through_pr()`), and no
  code reads the signed-in account's role on the repo.
- The local close can't be reused for a direct landing under `pr`: it archives the issue and
  removes the worktree and branch before it pushes, and none of that can be undone when the
  remote refuses the push.

## Outcome

- A base branch on `land = "pr"` may name, in one new opt-in key, the lowest GitHub role that may
  also land directly (placeholder `[git] direct`: `admin`, `maintain` or `write`). Unset, nobody
  may, and every repo behaves exactly as today.
- For an account at or above that role, `/sdlc:close`'s question keeps `yes`, which proposes a
  pull request as for everyone, and adds one answer, `yes, land it directly`. Every other account
  sees today's question, word for word.
- `yes, land it directly` puts the change on the remote's base branch before anything local
  moves: it reads the remote, refuses a local base that is ahead or a change that is behind,
  builds the `Close` commit without moving a branch, and pushes it, unforced, to the remote's
  base. Only after that push succeeds does it finish locally (the base fast-forwarded, the issue
  archived, the worktree and branch removed).
- A refused push, because the remote moved or GitHub refused it, changes nothing here or there,
  says why in GitHub's words, and names the two ways on: close again, or propose it.
- The key decides who is offered the answer; GitHub's reply to the push is the authority. A
  ruleset that refuses the push is a refusal like any other, and the docs say the key is no
  boundary.
- A change can't grant itself: the key is read from the base branch, never the change's own
  config, and the factory's landing shows a change that sets it as it does every other close key.
- A change already proposed still finishes through its pull request, and a directly landed one
  is told apart in history (`Sdlc-LandedVia: way=direct`), so `status`, the board, release and
  the retrospective read it as landed.

- **Moves O3:** an owner on a pull-request repo closes a change in one run, with no wait on a
  merge they would approve themselves.

## Adds or removes

It adds a config key, a read of the account's role through the tracker, one answer on close's
question, and a second way for close to push the base branch. Removing something wouldn't do:
`land = "local"` already is the direct way, but it is one way for everyone, and the person ruled
out a third value. Left out on purpose: a direct way for release, the retrospective, setup, the
register move and drops, which stay on the pull-request path; switching a proposed change to
direct; reading a ruleset's bypass list; a setup question for the key; and the factory train's
direct landing, which is seed 2026-12-30-8.

## Affected

- **Area:** closing a change where the base branch lands through pull requests.
- **Files & components:** `scripts/closing.py` (`_close_pr()` and its question, `_pr_commit()`,
  `_push()`, `_local_ahead()`, the proposals record); `scripts/sdlc.py` (`DEFAULTS["git"]`, the
  key's validation, `close --check`'s report, the handoff argv builders);
  `scripts/trackers/github.py` (the role read, beside `land_facts()`); `scripts/run_records.py`
  (`PROPOSAL_LIFECYCLE`, `proposal_state()`); `plugins/factory/scripts/landing.py`
  (`CLOSE_KEYS`, and its reader of `Sdlc-LandedVia`); `skills/close/SKILL.md` and
  `pull-request.md`; `docs/REFERENCE.md`, AGENTS.md; the tests of each, with
  `tests/test_skills.py`'s pin on which steps push.
- **Downstream:** hosts on `land = "pr"` that set the key. A host that doesn't sees no change.
- **Contracts:** *Only the named steps push* (a new caller of `_push()`, never a new `git push`
  and never forced); *Landing through a pull request*; *Closing* (every git step one git refuses
  when something would be lost, a rerun resumes); *Trackers* (core never calls `gh`); the
  lifecycle tables; *Metrics* (the trailer format is extended, never redefined); every WAIT's
  dialog and preview rules.

## Constraints

- Never forced, and never a rebase: a direct landing of a change behind the remote's base is
  refused, since ship's gate and review ran on the old base and nothing reruns them.
- The role is read in the run that asks, with a timeout, never from `--check` or a cache;
  unknown, signed out or timed out means the answer isn't offered.
- The direct push happens whatever `[git] push` says, as the pull-request path's own push does,
  and the question says so.
- The choice is recorded before the push, in a field nothing reads as a pull request, so a run
  that stops between the push and the local finish resumes as a direct landing.
- A broken base config still refuses (679): the key is never read from a config that won't
  parse.
- In this repo close hands itself to the merged script: the chosen way must survive that
  handoff.
- If the review proves too wide, it may be cut in two: the key, the role read and `--check`'s
  report first; the landing and its question second.

## Open questions

- What does GitHub return as the account's permission for an organisation's custom role, and do
  `admin`, `maintain` and `write` cover it? The research did not check GitHub's API; one read on
  a real organisation repo should settle the values.
- ~~The key's name and where it lives: `[git] direct`, or another?~~ Resolved: `[git] direct`,
  beside `land`, read from the same commit (spec R1, R2).
- ~~How do `status`, the board and `sdlc.py checkout` show a change whose direct push landed but
  whose local finish hasn't run?~~ Resolved: `status` and the board say it is landing directly
  and that close finishes it; `checkout` never adopts it (spec R17).
- ~~Does `/sdlc:publish`, which already pushes the base branch under `pr` with no role check, need
  the same key, or is it out of scope here?~~ Resolved: out of scope; under `pr` close refuses a
  local base ahead of the remote, so publish can't land a change.
