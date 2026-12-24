---
id: 547
slug: closing-list-markers-and-board-alias
tier: 1
impact: patch
stage: shipped
created: 2026-12-24
opened: 2026-12-24T06:55Z
updated: 2026-12-24
shipped: 2026-12-24
idea:
depends_on:
serves: none
origin: self
---

# 547 — Closing keywords before a list marker are defused, and the board links issues through an SSH alias

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two review nits, both on GitHub remotes, both left open when their changes landed:

- **2026-12-23-3.** `CLOSING_PAIR_RE` in `scripts/trackers/github.py` decides which references
  after a closing keyword `defused()` puts in backticks, so a pull request's text never closes
  someone's issue when it merges. Between the keyword and the reference it allows white space, a
  colon, markdown's marks and an HTML tag, but not a list marker at a line start: `Fixes:\n- #12`
  and `Fixes:\n1. #12` are sent unquoted, as are `fixes&nbsp;#12` and
  `fixes [the bug](https://github.com/o/r/issues/12)`. The pattern's own comment says it errs
  towards a match, since a miss closes somebody's issue; these shapes are misses. Raised by 532's
  security review, round 1.
- **2026-12-23-22.** The board builds its issue links from the remote's URL with its own pattern
  (`GITHUB_RE` and `_issue_base()` in `scripts/board.py`). 542 taught the tracker to know a remote
  reached through an SSH host alias (`git@gh-work:o/r.git`, whose `ssh -G` hostname is GitHub's)
  as GitHub's, but the board's copy of the rule still reads only `github.com`, so a repo on such a
  remote shows no issue links. Left undone by 542; read from the code, not tried.

## Outcome

- `defused()` puts the reference in backticks for each of `Fixes:\n- #12`, `Fixes:\n+ #12`,
  `Fixes:\n1. #12`, `Fixes:\n1) #12`, `fixes&nbsp;#12` and
  `fixes [the bug](https://github.com/o/r/issues/12)`: a test for each, which fails without the
  change. The shapes it already quotes, and text it already leaves alone, are unchanged, as their
  tests show.
- With the change's numbers taken from GitHub and a remote of `git@<alias>:o/r.git` whose
  `ssh -G` hostname is GitHub's, the board's issue links are `https://github.com/o/r/issues/<n>`:
  a test with a fake `ssh`, which fails without the change. A plain `github.com` remote links as
  before, and any other host has none, as today.
- The board still writes nothing, serves `127.0.0.1` alone, and makes no network call.

## Adds or removes

The first widens a pattern that exists; it adds no rule. The second removes the board's own copy
of "is this remote GitHub's?" in favour of the one rule the tracker already keeps for an SSH alias,
so the two can't drift again.

## Affected

- **Area:** the GitHub tracker and the board.
- **Files & components:** `scripts/trackers/github.py` (`CLOSING_PAIR_RE`, `defused()`, its SSH
  alias reading), `scripts/board.py` (`GITHUB_RE`, `_issue_base()`), and their tests.
- **Downstream:** everything close, release and `/sdlc:review-pr` send to GitHub passes through
  `defused()`; the person reads the board's issue links. 536-pr-state-on-board-and-status, landing
  now, touches both files: this change starts from the base branch once it lands, and its build
  brings it up to date first. No declared dependency.
- **Contracts:** core never calls `gh`, and a tracker is loaded by path only where
  `archive.target` names it (AGENTS.md, *Trackers*); the board writes nothing and serves
  `127.0.0.1` alone (*The board*); the scripts run on Windows (`tests/test_windows.py`).

## Constraints

- The board makes no network call; `ssh -G` is a local read of ssh's configuration, and any
  subprocess follows the Windows rules (`encoding="utf-8"`, never `shell=True`).
- The pattern still errs towards a match: a pair of backticks too many is the cheap mistake.

## Open questions

- Does the board reach the tracker for the alias rule, as 536 now has it do for pull-request
  state, or does the rule move to core so the board needs no tracker loaded for a link?
- Does the person's throwaway-repo check that 2026-12-23-3 names gain these shapes, and where is
  that check written down?

## Approach

For 2026-12-23-3, allow between keyword and reference a list marker at a line start (`-`, `+`,
`*`, `\d+[.)]`), `&nbsp;` and other HTML entities, and a markdown link's `[text](` before a URL
reference, with one test per shape beside `defused()`'s existing ones. For 2026-12-23-22, have
`_issue_base()` take owner and repo from the same reading the tracker uses for an SSH alias
(`github.py`'s `SSH_URL_RE` and its `ssh -G` host check, reached as 536 has the board reach the
tracker, or a shared helper), drop the board's `GITHUB_RE`, and add a test with a fake `ssh` on
`PATH`.

Nits taken in: 2026-12-23-3, 2026-12-23-22
