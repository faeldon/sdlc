---
id: 606
slug: real-skip-review-cases
tier: 1
impact: none
stage: shipped
created: 2026-12-26
opened: 2026-12-26T05:34Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-26-13
depends_on:
serves: [O6]
origin: self
---

# 606 — Test skipped_reviews() against real `- SKIP REVIEW:` replies

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`skipped_reviews()` (`scripts/run_records.py`) reads a light run's builder report for the reviewers
it leaves out, one `- SKIP REVIEW: <reviewer>: <why>` line each, and the factory trims the review
panel by it. Its cases in `tests/test_run_records.py` are shapes 569's builder invented, since no
real reply existed when 569 landed; 569's round-1 code review asked for real ones once light runs
had written them, and its landing carried that forward as this seed. Light runs have now written
them: a reader tested only on invented shapes can miss how a builder really words the line, and a
missed skip runs a reviewer the builder judged needless, or a misread one drops a reviewer it
meant to keep.

Looked up 2026-12-26: the one real skip line in history is 586's,
`- SKIP REVIEW: behaviour: the diff only rewords prose and two refusal strings, whose
\`tests/test_bugs.py\` pins are updated; no branch or condition changes.` (its
`build/round-1.md`, at `d048a465^`). 590's report shows the other real shape, the tag named in
prose with no skip: `No \`- SKIP REVIEW:\` lines, because the diff touches sensitive paths (…)`
(its `build/round-1.md`, at `75335430`).

- **Moves O6:** the reader that trims a light run's review panel is proven on what builders
  really write.

## Outcome

- `tests/test_run_records.py` holds `skipped_reviews()` cases taken from real builder reports:
  586's skip line reads as `("behaviour", <its reason>)`, and 590's prose mention reads as no skip
  and no problem.
- Any other real `- SKIP REVIEW:` line in history or in an open change's `build/` at build time is
  added the same way.
- The invented cases stay where they test an edge no real reply has shown yet (a bad separator, a
  reviewer named twice, `none`).
- `./check.sh` passes.

## Adds or removes

Adds test cases only. Removing something underneath would not do it: the invented cases are what
the reader was proven on, and only real replies prove it on what builders write.

## Approach

- Find every real skip line: `git log --all -G'^\s*[-*] SKIP REVIEW:' -- '.sdlc/work/*/build/round-*.md'`
  and each open worktree's `build/round-*.md`. On 2026-12-26 that was 586's alone; 590's report
  mentions the tag in prose.
- In `tests/test_run_records.py`, beside the existing `skipped_reviews()` cases, add each real
  line, copied as it was written (its backticks included), with the pair it must read as, and
  590's prose line as a case that yields no pair and no problem. Name the change each came from in
  the case's id or a comment, so a later reader can find it.
- Keep the invented cases that test edges no real reply has; drop one only where a real case now
  tests the same shape.
- No change to `skipped_reviews()` unless a real line misreads, which would then be a bug the
  builder reports as a decision rather than fixing silently.
