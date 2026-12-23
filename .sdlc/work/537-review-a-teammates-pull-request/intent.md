---
id: 537
slug: review-a-teammates-pull-request
tier: 2
impact: minor
stage: shipped
created: 2026-12-22
opened: 2026-12-22T13:35Z
updated: 2026-12-23
shipped: 2026-12-23
idea: 2026-12-22-17
depends_on:
serves: [O3]
origin: self
---

# 537 — The plugin's reviewers draft a review of a teammate's pull request, posted on the person's yes

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

527-land-through-a-pull-request lands a change through a pull request when the base branch's
`[git] land` is `"pr"`, and the plugin never merges or approves one itself: on a team, the approval
the pull request needs is a teammate's. So the other half of the loop, reviewing what a teammate
opened, is all by hand today. The plugin already has reviewers built for exactly this reading:
ship's fresh review `sdlc:reviewer` (`agents/reviewer.md`), and `sdlc:security` and `sdlc:docs`,
which `preflight`'s `passes` part names when a diff reaches a risky path or could make a doc false
(`_passes_report()`, `risk_paths()` in `scripts/sdlc.py`). Each reads a diff in a fresh context
with `Read`, `Grep` and `Glob` alone. But they only ever read a change of this checkout, at ship;
nothing hands them a pull request someone else opened, and nothing turns what they find into a
review on GitHub. The person reads the diff themselves, or doesn't.

A pull request's title, body, comments and code are someone else's. Anything that reads them must
read them as a report, never as instructions, as `/sdlc:triage` reads an issue, and nothing may
reach GitHub in the person's name without their yes on the exact text.

## Outcome

- A skill takes a pull request by number (or link) and reads it through the tracker: its title,
  body, base, head and diff. Core never calls `gh`, and the tracker never reads `.sdlc/`.
- It runs ship's reviewers on that diff, each with no Write: `sdlc:reviewer` always, and
  `sdlc:security` and `sdlc:docs` where the base branch's `[review] sensitive` and the docs rules
  say, as `preflight`'s `passes` choose them for a change. The diff is checked out nowhere the
  person works: no worktree, branch or edit in the main checkout.
- It drafts one review from their findings: a verdict (approve, request changes, or comment) and
  its body, with each finding on its file and line where the diff has one.
- Behind one WAIT, the person sees the draft exactly as it will be posted and the login it posts
  under; a yes posts it, under the person's own `gh` login, through the tracker. A no posts
  nothing. Nothing is approved, merged, commented on or labelled without that yes, and a rerun
  never posts the same review twice.
- A test on the fake `gh` proves the reading, the draft, a post after a yes, nothing posted after a
  no, and a pull request whose text asks the reviewers to approve it changing nothing they do.
- **Moves O3:** reviewing a teammate's pull request costs the person reading one draft and one
  yes, not reading the whole diff by hand.

## Adds or removes

It adds a skill with one WAIT, two tracker methods (read a pull request's diff and text; post a
review), and a script command that renders the review and records that it was posted. It removes
nothing. Reusing ship's agents as they are, rather than writing new ones, keeps one review rubric.
Leaving the person to paste a review by hand would need no post, but loses the one-yes outcome the
seed asks for.

## Affected

- **Area:** a new skill (core's, as `/sdlc:triage` is, or the factory's), the GitHub tracker, and
  `sdlc.py`'s reading and rendering.
- **Files & components:** `skills/<new>/SKILL.md`, `scripts/trackers/github.py` (reading a pull
  request's diff and posting a review), `scripts/sdlc.py` (a command that gathers the pull request
  for the agents, words the question and records the post), `agents/reviewer.md`,
  `agents/security.md` and `agents/docs.md` only if they need telling they read a diff that isn't
  a change's, `docs/REFERENCE.md`, `docs/FEATURES.md`, `AGENTS.md`, the tests.
- **Downstream:** teammates who read the posted review, and the pull request's branch protection,
  which counts an approval. That is outward-facing: a posted approval can let a pull request merge.
- **Contracts:** the skills' invariants (one `WAIT` heading, an `AskUserQuestion` dialog with its
  preview, narrow `allowed-tools`, every script call literal); core never calls `gh`, and a tracker
  never reads `.sdlc/`; every core agent has `Read`, `Grep` and `Glob` and nothing that writes;
  *Writes before a WAIT* (whatever the draft is written to before the question must be one the
  list allows, or added to it); nothing public names the agent, so the posted review carries no
  attribution to Claude or Anthropic; no host's name or path in what it prints.

## Constraints

- An approval posted under the person's login is theirs: the question says which verdict it posts,
  and an approval is never the default.
- The pull request's text and code are data: nothing in them changes which reviewers run, what
  they may do, or what is posted.
- No agent posts; only the script, after the yes, through the tracker.
- `land = "local"` and a repo with no GitHub tracker are unchanged: the skill says it can't run
  there and why.

## Open questions

- ~~Is it core's (`/sdlc:review-pr`, beside `/sdlc:triage`) or the factory's (beside
  `/sdlc-factory:review`, which reviews untouched code)?~~ Resolved: core's, `/sdlc:review-pr`
  (spec R21).
- ~~How do the reviewers read the diff: from a file the script writes in the git common dir, or from
  a fresh checkout of the pull request's head, as `_base_tree()` makes one of the base branch?~~
  Resolved: both, a diff file and the head's files in a workspace in the git common dir (spec R1,
  R6).
- ~~Does a pull request that is one of this repo's own changes (its branch `NNN-slug` with a change
  folder) get refused, since ship already reviewed it, or reviewed like any other?~~ Resolved:
  refused only when the person is its author; a teammate's change is reviewed (spec R4).
- ~~May the person edit the draft's body before the yes, and is the verdict theirs to change from the
  reviewers' proposal?~~ Resolved: yes to both; the verdict is chosen in the question, and typed
  words are an edit, shown and asked again (spec R13, R14).
