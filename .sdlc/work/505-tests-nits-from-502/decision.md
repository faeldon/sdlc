DECISION: ESCALATE

**Why:** All five nits from 502 are covered by tests only, and no production code changes. The gate is green, and the code, docs and behaviour reviewers all returned PASS in round 1. The one thing holding it back is `D1`, an unticked line in `decisions.md`. The builder raised it, the person hasn't answered it, and it isn't marked as a default.

**Open items:**
- `tests/test_train.py:2819`: the `nxt in (…)` regex stops at the first `)`, so a branch tuple containing a call would be read short (code reviewer, NIT).
- `tests/test_indicators.py:665`: the `rework_chains` test never has two changes rework the same earlier change, so branching chains are untested (code reviewer, NIT).

**Decisions to confirm:**
- ESCALATED: D1: The builder judged the intent's "unlisted" nit to be wrong. The default `[light] rounds` (2) are below `rounds` (3), so that half already fails if either the question's or the preview's no-sensitive-list rule breaks. It kept that test and pinned the premise with `factory._docs_round_can`. The line is unticked and carries no `default` marker, so I treat it as blocking, and only the person can tick it. It answers the intent's open question, which would otherwise have removed the test.
  - OPTION: Keep the half and the premise pin, as built — a test that does catch a bug stays, and a change of defaults can't make it vacuous.
  - OPTION: Remove the half, as the nit proposed — less test code, but it loses a check that already fails when the rule breaks.
  - WHY: The builder showed the half can fail, so removing it would drop real coverage.

**Other reasons to escalate:** none. Neither NIT is a Critical or High finding.

**What the person should see at the landing:**
- SHOWN: `DRIVER_STEPS` is gone from `tests/train_driver.py`. The step check now reads `drive_train`'s `nxt == "…"` and `nxt in (…)` branches from its own source with `inspect`. Only `tests/test_train.py` imported the constant.
- SHOWN: The reask branch in `tests/train_driver.py` now writes its reply through `_recorded()`, so a reask reply is vouched like every other reply the driver writes.

**For the person at ship:** Look first at `tests/train_driver.py`, then at the step check in `tests/test_train.py`. The change touches no published interface, and no host sees it.

- IMPACT: none — only tests change, and no one holding the previous release receives anything different.

`notes.md` does not exist, so there are no undone items to disposition.
