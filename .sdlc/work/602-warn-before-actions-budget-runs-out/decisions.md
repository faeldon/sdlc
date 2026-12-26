# Decisions

- [x] D1 (builder round 1, default): A spent budget with nothing burning still warns, with a raise of at least $1. Going ahead with that unless told otherwise. → settled by the approver: R1 says the forecast returns the warning text "when the budget is already spent", and R3 gives that case its own wording ("is spent, so remote gates fall back here until <date>"). The spent case is the spec's, and `test_forecast_warns_only_within_the_days_before_the_reset` covers it.
  - OPTION: spent wins — the warning stays up all the time gates fall back; the amount is a floor, not a forecast
  - OPTION: a rate of 0 wins — matches R1's list literally; the warning disappears a day after the budget is spent, while every gate still falls back
  - WHY: R1 names both cases, and they meet once a spent budget stops every run and the report's newest day reads 0
  - REASON: spec
- [x] D2 (builder round 1, default): A malformed entry that the readers would count, or can't tell the product of, fails the whole read (no warning). An entry for another product is skipped, whatever its shape. Going ahead with that unless told otherwise. → settled by the approver: R7 says a reply that isn't JSON or lacks the fields gives no warning. R8 puts one malformed entry per shape under test in `test_billing_readers_take_each_shape`. The security review confirmed the readers raise on a reply they can't place. A failed read leaves the gate unchanged, which is the intent's own rule.
  - OPTION: fail the read — a guess never under-counts spend; a GitHub shape change silences the warning until the readers are fixed
  - OPTION: skip the entry — the warning survives one odd entry; the spend it misses makes the forecast late
  - WHY: the intent says a failed read gives no warning, and a late forecast is the failure this change exists to prevent
  - REASON: spec
- [x] D3 (builder round 1, finding): Verification step 1 (capturing a real reply before the build) hadn't been done, so the builder did it on this clone: two read-only `gh api` GETs, whose token has `admin:org`. Only the reply's shape went into the fixtures, with every name replaced and every figure made up, and the capture was deleted. The real replies differ from the docs' examples in one way that matters: `date` is a timestamp, and one day can hold several items. → decided: seen at landing
- [x] D4 (builder round 1, finding): the forecast already warns on this clone. `remote_gate.py budget` says the Actions budget runs out in about 1.3 days, before the month resets, so the remote gates may fall back here from around Dec 27 unless it is raised. → decided: seen at landing
