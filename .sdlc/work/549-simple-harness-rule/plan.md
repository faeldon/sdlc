---
id: 549
slug: simple-harness-rule
kind: plan
created: 2026-12-24
updated: 2026-12-24
---

# 549 — Every change applies the simple-harness principles, written once in the product doc · plan

> A Tier 1 change with a plan, since its Approach touches three docs. Written after reading them,
> the guide they answer to and the tests that pin their shape.

## Files to change

- `.sdlc/PRODUCT.md`: `## Principles` after `## Problem`, and one bet at the end of `## Bets`, in
  the words of the draft the retrospective was offered.
- `AGENTS.md`: `## Design rule` between `## Commands` and `## Architecture`, pointing at the
  Principles. `## Architecture` is at 400 of its 400 lines, so nothing goes into it.
- `.sdlc/REVIEW.md`: `## Pass 3 — Cost and simplification` after Pass 2, one class under it. The
  heading is the guide's, so `test_this_repos_answers_are_guide_keys` can place the block.
- `.sdlc/work/549-simple-harness-rule/intent.md`: `proposed: [I1]`, which the Outcome names and the
  scaffold lacks. `scripts/retro.py` scores I1 done from that line alone.
- `.sdlc/work/549-simple-harness-rule/checks.md` (new).

No code changes, and nothing in `defaults/` or `guide/`, so `sdlc.py record` isn't needed.

## Work order

1. `checks.md`, each check seen to fail.
2. `PRODUCT.md`: the section the other two point at.
3. `AGENTS.md`'s rule, then `REVIEW.md`'s class.
4. The intent's `proposed:` line.

## Tests

Only a revert could undo any of this, so each outcome is proved by a check in `checks.md`, not a
new suite test. Four tests already in the suite hold the limits:
`test_agents_md_architecture_stays_a_map`, `test_agents_md_fits_100_columns`,
`test_this_repos_answers_are_guide_keys` and `test_this_repos_answers_restate_no_guide_block`.

## Rollback

`git revert` covers all of it: prose only, nothing written outside the repo.
