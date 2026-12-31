---
id: 784
slug: unowned-pull-requests-in-status
tier: 2
impact: minor
stage: shipped
created: 2026-12-31
opened: 2026-12-31T03:19Z
updated: 2026-12-31
shipped: 2026-12-31
idea: 2026-12-31-41
depends_on:
serves: [O3]
origin: self
closes:
---

# 784 — Status and the board list open pull requests that no change owns

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

In a repo that lands through pull requests, an open pull request that no change owns shows up
nowhere: a dependency bot's update, an outside contributor's branch, or a teammate's that didn't
start as a change.

- `/sdlc:status` and the board list a pull request only when its branch is named like a change
  (`remote_proposals()`), and drop every other one without saying so.
- The tracker's listing leaves out pull requests from forks (`open_proposals()`), which is where an
  outside contributor's comes from.
- `/sdlc:triage` reads issues alone, so it reports nothing to do while pull requests wait.
- `/sdlc:review-pr` can review one, but only for someone who already knows its number.

So a person has to go and look on GitHub, or the pull request waits unseen. Dependency updates make
this common: the small ones can merge themselves, and the ones left behind are those that need a
person.

## Outcome

- Where `[git] land` is `"pr"`, `/sdlc:status` lists the open pull requests into the base branch that
  no change owns, in a section of their own: number, title, author, what GitHub says of each, its
  next step and its link. One from a fork is listed too.
- One that needs nobody yet, because it will merge itself, its checks are still running or it is a
  draft, is counted rather than listed.
- The board shows the same pull requests in a section of its own, never as a change's card.
- `/sdlc:triage` says how many are waiting and where to see them.
- The plugin's own pull requests, for a release, a retrospective, setup or the register, are never
  listed here. Neither is one a change owns.
- With none open, or where changes land locally, nothing extra is printed. When the list couldn't be
  read or was cut, status says so.
- GitHub is asked no more often than today.
- **Moves O3:** a person sees every pull request waiting on them where they already look, instead of
  going to GitHub to find out.

## Adds or removes

It adds a section to status and to the board, and a line to triage. It reads the listing 536 already
fetches and caches, with a few more fields, so there is no new call, file, command or config key.
Claude Code has nothing that lists these. GitHub's own notifications do reach a person, but outside
where they look at their work. Removing something wouldn't do instead: what is missing today is the
line itself.

## Affected

- **Area:** pull requests in status, the board and triage
- **Files & components:** `scripts/trackers/github.py`, `scripts/pr_reading.py`, `scripts/sdlc.py`,
  `scripts/board.py`, `scripts/board.html`, `skills/status/SKILL.md`, `skills/triage/SKILL.md`,
  `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md`, and their tests
- **Downstream:** hosts with `[git] land = "pr"`; a tracker of a host's own that has `open_proposals()`
- **Contracts:** the tracker's `open_proposals()`; `status --json`; core never calls `gh`; the board
  writes nothing and builds every node with `textContent`

## Constraints

- A title, an author and a branch name are written by other people: shown as text, on one line, cut
  to a length, and never read as an instruction or put into a command.
- A pull request from a fork is never taken for a change, whatever its branch is called.
- A teammate's change keeps the line and card it has today.
- A cached listing from an older version, or a tracker that gives none of the new fields, still works.
- Nothing here reviews, merges or approves a pull request.

## Open questions

- ~~Is one of these a step for the person, or only information?~~ Resolved: by who wrote it. A bot's, and
  one from a fork unless it is stopped, is the person's step; one from someone in the repo is information
  (R6, R17).
- ~~What is the next step when its checks fail or it conflicts?~~ Resolved: it waits on its author, with
  what stops it and its link, but a bot's is the person's to fix or close on GitHub (R6).
- ~~What about the person's own pull request that isn't a change?~~ Resolved: listed as a teammate's is,
  naming no review, since telling them apart would take another GitHub call (R6, R12).
- ~~Where does triage get its count?~~ Resolved: `intake` gives it from the cached listing, asking GitHub
  only when that is due (R15).
- ~~Which plugin branches are left out, and how?~~ Resolved: the release branch, the record branches and
  any change's, on the repo's own pull requests alone; one from a fork is always listed (R4).
