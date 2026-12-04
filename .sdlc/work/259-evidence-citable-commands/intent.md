---
id: 259
slug: evidence-citable-commands
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T09:16Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on: [255]
fixes: [2026-12-04-33]
serves: [O6]
origin: host
---

# 259 — Builders cite commands the evidence check can read, so a chained run doesn't cost the mend

## Problem

`evidence_problems()` (`plugins/factory/scripts/factory.py`) rightly refuses a cited command that
ran only as part of a `;` chain: the chain's exit is its last command's, so it doesn't tell for
the others ("it ran only as part of `…`, whose exit doesn't tell for it: run it on its own"). A
`&&` chain that exited 0 does tell (`_part_exit()`). But nothing tells the builder or the resolver
so. `plugins/factory/agents/builder.md` and `resolver.md` ask for `## Evidence` without saying how
to run what they'll cite, and builders keep running their checks as one
`pytest …; ruff check …; ruff format --check …` call and citing each part.

On 2026-12-04 it cost a mend on every builder that ran here: 253, 254 and 258 each stopped after
round 1's report on that problem, and in a host one change, its mend already spent, was shipped by
hand. 258's builder also cited a single test it never ran on its own. Each mend fixed it, but a
run has one mend per role, so a second evidence problem in the same run stops it for good.

## Outcome

- The builder's and the resolver's briefs say, where they ask for `## Evidence`, to run each
  command they'll cite as its own call, or to join them with `&&`, never `;`, and to cite only a
  command as it ran.
- The refusal itself says how to fix it: "run it on its own, or join it with `&&`", so the one
  mend fixes it on the first try.
- Tests pin both: a test fails if either brief stops saying it, and one if the refusal's words
  drop the `&&` way.
- **Moves O6:** a build stops for its person only for what needs them, not for evidence cited in
  a form the check can't read.

## Approach

- In `builder.md` and `resolver.md`, add one sentence to each `## Evidence` instruction: run each
  cited command as its own call, or join with `&&` and never `;`, and cite it exactly as it ran.
  Build on 255's wording there (its `!` for an expected non-zero exit), which lands first.
- In `evidence_problems()`, change the chained-part refusal's wording to name the `&&` way. Its
  logic is unchanged.
- Tests: one reading both briefs (beside the factory's existing agent-brief tests), and one in
  `tests/test_evidence_record.py` asserting the refusal's words.

## Constraints

- Evidence is judged only against the session's own record (244); this change edits no rule of
  what passes.
- 255's edits to the same briefs and function land first (`depends_on: [255]`).

## Open questions

- Should the behaviour reviewer's brief get the same line? It cited a `cat` of the gate record it
  never ran on 253, 254, 255 and 256 (read with Read instead). That's not filed yet; it could be
  taken in here as a third brief, or filed as its own bug.
