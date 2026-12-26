---
id: 610
slug: trust-what-is-committed-and-trusted
tier: 1
impact: patch
stage: shipped
created: 2026-12-26
opened: 2026-12-26T12:53Z
updated: 2026-12-26
shipped: 2026-12-26
idea:
depends_on: []
serves: [O6]
origin: self
---

# 610 — The leak scan reads what is committed, a drop reads only trusted comments, and an unreachable skip goes

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Three robustness nits, each left by a review that landed:

- **2026-12-26-32**, from the security review of 594-landing-scans-every-pushed-file:
  `plugins/factory/scripts/train.py:1430`, the landing's leak scan reads each pushed file from the
  working tree. A symlink is checked by what it points at, not by the text git pushes, and a dirty
  tree can hide a hit in the committed content. It should read each pushed file's committed content
  (`git cat-file blob HEAD:<path>`).
- **2026-12-26-31**, from the security review of 590-retro-reads-the-issue-register:
  `scripts/sdlc.py:9512`, `issue_drop()` takes an overflow `intent.md` comment from any author.
  `history_of()` and `view()` keep only comments whose `authorAssociation` is in `TRUSTED`; this
  reader doesn't, so anyone who can comment on the issue can feed the retrospective a drop's intent.
- **2026-12-26-23**, left undone by 587-pin-what-no-test-proves: `register_github._post_once()`
  (triage's verdict comment) keeps its own `sending` skip, `there()`, which reads `verdicts(home)`,
  a read of its own rather than `plan()`'s view. 587 looked only at `_Run.once()`. Whether `there()`
  can ever find what a lagging listing hides is unchecked.

- **Moves O6:** what the landing pushes and what the retrospective reads from GitHub are both
  judged on what can be trusted: the committed bytes, and comments from trusted authors.

## Outcome

- The leak scan reads each pushed file's committed content. A test with a symlink whose target
  text holds a refused line, and one with a clean working tree over a committed hit, both fail on
  today's code and pass after.
- `issue_drop()` takes an overflow `intent.md` comment only from an author whose
  `authorAssociation` is in `TRUSTED`. A test with an untrusted author's overflow comment shows it
  ignored.
- `_post_once()`'s `there()` skip is either shown reachable by a test, and kept, or removed, with a
  test that a second post still posts once. The builder's report says which, and why.
- `./check.sh` passes.

## Adds or removes

It changes what two readers trust, and may remove one skip. Nothing underneath could be removed
instead: the scan and the drop reader are needed, and each reads the wrong thing today.

## Affected

- **Area:** the factory's landing leak scan, the retrospective's issue reader, and triage's comment
  poster.
- **Files & components:** `plugins/factory/scripts/train.py`, `scripts/sdlc.py` (`issue_drop()`),
  `scripts/register_github.py` (`_post_once()`), and their tests.
- **Downstream:** every factory landing's leak gate; `retro`'s drop count through a pull request;
  `/sdlc:triage`'s verdict comment.
- **Contracts:** a landing gate is red with nothing run while a folder it covers holds a line the
  leak scan refuses; core never calls `gh` but through the tracker.

## Constraints

- The leak scan must still refuse every line it refuses today. Reading committed content may only
  add hits, never lose one.
- `issue_drop()` must keep reading drops filed by the repo's own people as today.
- 589 (the register moving to GitHub issues) edits `register_github.py` and `sdlc.py` too: keep
  each edit to the named function.

## Open questions

None.

## Approach

Nits taken in: 2026-12-26-23, 2026-12-26-31, 2026-12-26-32.

In `train.py`, read each pushed path's content with `git cat-file blob HEAD:<path>` (through the
script's own git helper, with `git_env()`) instead of the working tree, and keep the scan's lines
and file names as they are. In `scripts/sdlc.py`, filter `issue_drop()`'s overflow comments by
`authorAssociation in TRUSTED`, as `history_of()` and `view()` do. In
`scripts/register_github.py`, write a test that tries to reach `there()`'s skip; keep it if the test
reaches it, otherwise remove it and pin that a rerun still posts once.
