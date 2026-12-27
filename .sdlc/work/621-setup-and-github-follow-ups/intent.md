---
id: 621
slug: setup-and-github-follow-ups
tier: 1
impact: patch
stage: shipped
created: 2026-12-27
opened: 2026-12-27T01:41Z
updated: 2026-12-27
shipped: 2026-12-27
idea: [2026-12-27-3, 2026-12-27-5, 2026-12-26-50]
depends_on:
serves: [O1, O2]
origin: self
---

# 621 — Setup reads enough history to advise and offers to fix a refused base, and the GitHub posters resend what they didn't post

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Three follow-ups the pull-request work left undone, each carried forward when its change landed:

- **2026-12-27-3 (from 603): setup's landing question gives no advice on a busy one-author repo.**
  `scripts/trackers/github.py`'s `land_facts()` counts the base branch's authors from one page of
  `LAND_PAGE` (100) commits since `LAND_DAYS` (90) days ago, and sets `capped` when the page is
  full. On this repo, read live, one author filled that page well inside the 90 days, so `capped`
  held and `closing.land_advice()` recommended nothing: a capped count of one can't say whether a
  second person committed further back. Any busy repo with one author gets no recommendation.
- **2026-12-27-5 (from 618): setup doesn't offer to fix a refused `git.base`.** `/sdlc:setup` asks
  for the base branch only when `config` gives `git.base_source` as `unset`
  (`skills/setup/drafts.md`, Step 2). Since 618, a `[git] base` that can't be used (one that reads
  as an option, say) is `git.base` null with `git.base_source` `refused: <why>`, a problem in
  `status` and a refusal from every command that writes. Setup says nothing of it, so the person
  has to edit `.sdlc/config.toml` by hand.
- **2026-12-26-50 (from 610): a stopped post is never resent when an older one is there.**
  `scripts/register_github.py`'s `_post_once()` records `sending` before it posts and, on a rerun,
  asks `there()` whether the stopped run's post landed. `post_verdict()`'s `there()` is
  `number in verdicts(home)`, any verdict on the issue, and `post_notes()`'s is
  `ident in seen["notes"]`, any notes for the entry. A run that stopped after `sending` but before
  a *new* verdict or new notes went up, on an issue that already holds an older one, reads the
  older as this one, records it `done`, and never posts the new one: the repo's record says one
  thing and the issue another.

## Outcome

- `land_facts()` reads further pages of the base branch's commits, until the 90-day window ends,
  `LAND_TEAM` (2) distinct authors are seen, or a page cap is reached, whichever comes first, and
  sets `capped` only when it stopped at the cap with the window not ended and fewer than
  `LAND_TEAM` authors seen. A one-author repo whose history fits under the cap now gets `local`
  recommended. Tests drive the fake `gh` through two pages (a second author on page two, and one
  author over two pages ending inside the window) and through the cap.
- When `config` gives `git.base_source` as `refused: <why>`, `/sdlc:setup` says why and asks for
  the base branch as it does for `unset`, and its draft writes `[git] base` with the answer. A
  test pins that `drafts.md` asks in both cases, and setup's `readiness` reports the refused base
  as not complete, so setup is run for it.
- `post_verdict()`'s `there()` holds only when the issue's newest verdict by a member is the one
  this call posts (the same `verdict`, `ref` and `why`), and `post_notes()`'s only when the
  entry's notes on GitHub are this call's text. A test stops a run after `sending` on an issue
  holding an older verdict (and an entry holding older notes), reruns it, and sees the new one
  posted once; it fails with today's `there()`.
- `./check.sh` passes.

- **Moves O1:** a first setup on a busy repo gets a recommendation for how changes land, and a
  refused base is fixed from setup rather than by hand.
- **Moves O2:** a verdict or notes a stopped run never posted are posted on the rerun, not lost.

## Adds or removes

It adds paging to one tracker read, one condition to setup's question, and narrows two `there()`
checks. The paging could be avoided by reading the contributors list instead, but that has no
time window and counts squash-merged authors differently; the window is what the question rests
on. Nothing is removed underneath.

## Affected

- **Area:** the GitHub tracker, setup, and the issues register's posting.
- **Files & components:** `scripts/trackers/github.py` (`land_facts()`, `_authors()`, a page cap
  beside `LAND_PAGE`), `scripts/closing.py` (`_land_facts()` passes how many authors are enough,
  if the tracker interface takes it), `skills/setup/drafts.md` (Step 2's base question),
  `scripts/sdlc.py` (`cmd_readiness()`, if it doesn't already count a refused base),
  `scripts/register_github.py` (`post_verdict()`, `post_notes()`), `docs/CONTRIBUTING.md`
  (*Writing a tracker*'s `land_facts` line), `docs/REFERENCE.md` where it says what the landing
  question reads, and tests in `tests/test_pull_request.py`, `tests/test_setup*.py` and the
  register's tests.
- **Downstream:** a host's first `/sdlc:setup` (its landing question and base question), and
  triage and `/sdlc:idea`'s notes on a repo whose register is on GitHub issues.
- **Contracts:** the tracker interface (CONTRIBUTING.md, *Writing a tracker*: a tracker never
  reads `.sdlc/`; a new keyword argument has a default, so a tracker that doesn't take it still
  works); `readiness`'s `complete` errs towards false; the record is made before the issue is told
  (*Intake*), which this keeps; setup's skill invariants (`tests/test_skills.py`).

## Constraints

- `land_facts()` stays reads alone (`gh api` GETs), each call within its timeout, and the whole
  read bounded by the page cap, so setup never hangs on a long history.
- Nothing is posted twice: the narrower `there()` still finds a post that did land.
- The setup skill stays within its budget; the base question's wording is the one it has.

## Open questions

- The page cap: how many pages at most? Recommended: 10 (1,000 commits), which covers 90 days of
  all but the busiest repos and keeps the worst case at ten reads.
- Does the tracker learn `LAND_TEAM`, or page to the window's end alone and let core count?
  Recommended: core passes `enough=LAND_TEAM` as a keyword with a default, so the tracker stops
  early and a tracker that doesn't take it still works.

## Approach

**2026-12-27-3.** In `_authors()`, follow GitHub's paging (`page=<n>`, or the `Link` header's
`next` through `gh api --paginate` read page by page) up to `LAND_PAGES` pages, stopping as soon as
`enough` distinct authors are seen or a page comes back short of `LAND_PAGE` (the window has
ended). `capped` is true only when it stopped at the cap on a full page with fewer than `enough`
authors. `land_facts()` takes `enough: int = 2` and passes it on; `closing._land_facts()` passes
`LAND_TEAM`. Update the docstrings, CONTRIBUTING.md's interface line and `land_advice()`'s
"full page" wording.

**2026-12-27-5.** In `skills/setup/drafts.md`'s Step 2, ask for the base branch when
`git.base_source` is `unset` or starts with `refused: `, saying the refusal's reason first; Step
3's `[git] base` line already writes the answer. Check `cmd_readiness()` reports a refused base as
`missing` (add it if not), and pin both with tests.

**2026-12-26-50.** In `post_verdict()`, `there()` compares `verdicts(home).get(number)` with this
call's `verdict`, `ref` and `why`; in `post_notes()`, it compares the entry's notes as
`view()` parses them with this call's text, keeping whatever the notes reader can give (the text,
or its digest if the reader keeps only that). Add the stop-and-rerun tests.
