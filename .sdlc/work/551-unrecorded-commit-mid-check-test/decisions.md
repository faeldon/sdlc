# Decisions

- [x] D1 (builder round 1, default): Commit after the real `_unmerged()` has read the branch, not before as the Approach says? Going ahead with after unless told otherwise. → settled by the approver: the intent's Outcome requires the refusal at the branch's move, and a commit made before the real `_unmerged()` is refused earlier, at `verify` (`scripts/closing.py`, `_step_unrecorded()`). So only committing after the check can pin the order of the read, as `build/round-1.md` reports from trying the Approach's order and `reviews/round-1/code.md` agrees.
  - OPTION: after the real check — meets the Outcome, and fails when the read is moved; departs from the Approach's wording
  - OPTION: before the real check — follows the Approach's wording; close refuses at `verify`, so it can't meet the Outcome or pin the order of the read
  - WHY: only a commit the check didn't see depends on `c.verified` being read first
  - REASON: spec
