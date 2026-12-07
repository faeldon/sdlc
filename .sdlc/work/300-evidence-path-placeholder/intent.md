---
id: 300
slug: evidence-path-placeholder
tier: 1
impact: patch
stage: shipped
created: 2026-12-07
opened: 2026-12-07T09:35Z
updated: 2026-12-07
shipped: 2026-12-07
idea: [2026-12-07-14, 2026-12-04-56]
depends_on: [295]
serves: [O6]
origin: self
fixes: [2026-12-07-14]
---

# 300 — The evidence check reads a citation with the path placeholder as the command the session ran

## Problem

The repo's rule that no text names a home directory (write `<path-to-clone>`,
`tests/test_nothing_local.py`) and the evidence check's rule that a cited command is one the
session ran, as it ran it, contradict each other for any command run by absolute path. On
2026-12-07 288's behaviour reviewer cited three commands as
`… <path-to-clone>/.claude/worktrees/288-…/scripts/sdlc.py …`, and later the same day 293's cited
`… <path-to-clone>/.claude/worktrees/293-…`; `evidence_problems()` read each as "the session never
ran it", and each cost a paid mend (2026-12-07-14). The session record itself is written through
`_placeholders()`, which turns a worktree root into `<path-to-clone>` rather than into the worktree
path the reviewer cited, so the two sides never meet.

A smaller gap from 263 sits in the same judgement (2026-12-04-56): under `set -o pipefail` a red
pipeline is read as each stage's red, which is right for a plain citation but wrong for a negated
`! X` citation whose pipeline failed in a later stage.

## Outcome

- A cited command that differs from the one the session ran only where the citation writes
  `<path-to-clone>` for the main checkout's own path, or for a path under it (a worktree included),
  matches it, and is judged on that run.
- A `<path-to-clone>` that stands for any other path still doesn't match, so a citation can't
  borrow another command's run.
- The behaviour reviewer's brief tells it to cite as it ran, with the placeholder allowed, in the
  one form the check reads.
- A negated `! X` citation whose pipeline failed only in a stage after `X` is not read as `X`'s red;
  a plain citation is read as today.
- Every other refusal reads as it does today, and each change has a test that fails without it.

## Approach

- In `plugins/factory/scripts/evidence.py`, normalise the main checkout's path (and so every
  worktree under `.claude/worktrees/`) to `<path-to-clone>` on both sides before matching, in one
  helper the cited and the recorded command both pass through; keep `_placeholders()`'s record
  shape unchanged.
- In `_part_exit()` / `_expected_run()`, read a pipefail red as telling only for the last stage when
  the citation is negated.
- Update `plugins/factory/agents/reviewer-behaviour.md`'s evidence lines if they name a form the
  check now reads differently, and the docstring's rules (`test_the_evidence_docstring_holds_the_rules`
  keeps its words).
- **Moves O6:** a run stops only for evidence it can't trust, not for the repo's own privacy rule.
