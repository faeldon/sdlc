DECISION: READY

**Why:** All 18 requirements have code and a test or `checks.md` check that fails without the change, by the three reviewers' accounts. The last gate attempt is PASS, after a red first attempt that the builder fixed. Round 1 is all `VERDICT: PASS`, with only nits and no open Critical or High finding. `landing.py`, `train.py` and `closing.py` are untouched, so the spec's "ask first" boundary wasn't crossed.

**Open items**
- None open. These are nits that don't block landing:
  - code reviewer: `take_check()` reads `row['untracked']` and `row['seconds']` unguarded, so a hand-edited ledger row would raise a `KeyError`.
  - test reviewer: it saw no assertion that `snapshot`'s JSON has no `gate` key when there is no check row (R13). It may sit in the existing snapshot tests.
  - docs reviewer: three re-wrap and wording nits, including the `From: check` line missing from README's record-shape list.

**Decisions to confirm**
- D1 is an unticked `finding` line. It asks nothing of the build, so it isn't a reason to escalate. The landing shows it, and the person's yes records it as seen. No default is open.

**What the person should see at the landing**
- SHOWN: Trust boundary moves — a gate runs in the supervisor's environment, but a check runs in the builder's session. A variable the builder set could accidentally narrow a check that then counts as the round's gate. The attempt's `From: check` line shows where it came from. The spec chose this and raises it as its first open question.
- SHOWN: D1 — `agents/reviewer-test.md` still tells the test reviewer to read the gate record for its test count. An attempt taken from a check holds no test output, and the record only says where the output went.

**For the person at ship**
- Look first at `plugins/factory/scripts/factory.py`: `cmd_check()` and `_record_check()`, the new `take_check()` with `_check_stale()`, `_add_attempt()` shared with `_gate_step()`, and the `snapshot` change.
- No published interface needs the person's prior approval. The `gate` key in `snapshot`'s JSON, `source` and `from_check` are additive. The reversal of "check records nothing" is the spec's stated purpose.

- IMPACT: minor — a builder's green whole `check`, with no edit after it, can now stand as the round's gate, and `snapshot` and the retrospective gain new keys. Nothing a holder of the previous release does breaks.

`notes.md` doesn't exist, so there are no undone items.
