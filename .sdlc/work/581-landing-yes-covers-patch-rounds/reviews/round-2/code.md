VERDICT: PASS

The rework made the security change from last round. I found no Critical or Required finding.

- **Security.** `record_review_build()` now writes `<build id>` and the reply's digest to a vouched `<name>.build`. `_reply_current()` checks both. `cmd_agent` records this for `patch-review`, `patch-arbitrate` and a reviewer's `patch-mend`.
  - A builder that rewrites a `CHANGES` reply to `PASS` leaves a digest that no longer matches, so the reviewer is asked again.
  - `_train_verdicts()` weighs `verified.md` only through `_reply_current()`. A missing, rewritten or stale one sends the round back to `arbitrate`.
- **Docs.** The `AGENTS.md` hook sentence is back, and the 581 sentence now sits in the Autopilot block. No added README line passes 100 columns apart from table rows, which are single lines.

## Notes
- NIT: plugins/factory/scripts/train.py:451: D1 has the put-back carry each done round's own diff, while spec R15 says "from the first train round's `BASE-TREE` to the stacked tip". This is still an open default. Tick D1, or amend the spec when the change lands. {docs S med}
- NIT: tests/test_patch_round.py:846: the `- FIXED:` cases are copied from real `- BUILT:` lines in history, because no real `- FIXED:` report exists yet. That is acceptable until one does. {tests S low}
- Done well: the digest is tied to the script's own write, so one mechanism covers reviewers, mends and the arbiter. The tests break and fail as the build report says.
- Ran: the 10 patch-round tests matching `rewritten or records_a_train_round or fixed_lines`, which passed. I read the gate record (`round-2.gate.md`), which is green.
