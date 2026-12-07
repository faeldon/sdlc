---
id: 301
slug: missing-verdict-mends
tier: 1
impact: patch
stage: shipped
created: 2026-12-07
opened: 2026-12-07T12:11Z
updated: 2026-12-07
shipped: 2026-12-07
idea: 2026-12-07-28
depends_on:
serves: [O6]
origin: host
fixes: [2026-12-07-28]
---

# 301 — A reply with no verdict or decision line first is mended, not left to a rerun

## Problem

A reviewer reply with no `VERDICT:` line at all, or an approver reply whose `DECISION:` line isn't
first, stops a factory run with way `rerun` and no mend, and a rerun reads the same file and stops
again, because no step asks that role again. `run_state.py` chooses the way from which problems
count as replies (`replies`): only verdict or decision lines that exist and disagree
(`preamble()` in `factory.py`, `decision_preamble()` in `run_state.py`) put a reply on the mend,
reask and hand ladder, though `MEND_MARKERS` already maps "holds no VERDICT" to the `verdict-lines`
cause. It happened twice on 2026-12-07: a host's round-3 code reviewer whose session ended after
one sentence, and this repo's 300, whose approver wrote a sentence of preamble with
`DECISION: READY` run onto the same line. Both times the person had to remove the reply by hand.

## Outcome

- A reviewer reply that holds no `VERDICT:` line the script reads, and an approver reply that holds
  no `DECISION:` line it reads, are stops whose way is `mend` for that role, once a round; a reply
  still unread after its mend is `reask`, and after that `hand`, as for lines that disagree.
- The mend tells the role what the script found (no verdict, or a decision not first) and asks for
  one `VERDICT:` or `DECISION:` line first; the mend cause is recorded as today's `verdict-lines`
  (or the decision's) cause, so the retrospective counts it.
- A missing reply file is still `missing` (the role runs), and every other stop keeps its way.
- Each case has a test that fails on today's code: a verdict-less review and a late decision line
  each read as `mend`, then `reask` after one mend, then `hand`.

## Approach

- Count a reply that `_no_verdict()` (or the decision's no-decision problem) names as a reply in
  `run_state.py`'s `replies`, so the existing ladder takes it, and route its mend through the same
  `--task mend --role` path the disagreeing case uses, the prompt saying which shape the script
  found.
- Keep `preamble()` and `decision_preamble()` as they are for the disagreeing case; add the
  missing and late cases beside them rather than widening their meaning.
- **Moves O6:** a run stops for a person only when a role has been asked again and still can't
  answer in the shape the script reads.
