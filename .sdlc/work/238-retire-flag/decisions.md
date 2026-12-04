# Decisions

- [x] D1 (builder round 1, default): A bare id still offers retire as well as edit (or retag). Going ahead with that unless told otherwise. → settled by the approver: The intent's Outcome says "A bare id still edits (or retags)", and its Constraints keep the existing paths. The diff leaves the bare-id edit-or-retire question as it was, and README, FEATURES and REFERENCE say the same. Nothing asked for retire to be removed from a bare id.
  - OPTION: keep offering retire — nobody who retires by bare id today has to change; the edit-or-retire question stays for a bare id
  - OPTION: edit (or retag) only — each argument does one thing; anyone used to retiring by bare id must learn `--retire`
  - WHY: the intent's Outcome lists only additions, and the Constraints keep the existing paths; dropping retire from a bare id would remove behaviour nobody asked to remove.
- [x] D2 (builder round 1, default): No `--retag` flag on `/sdlc:bug` in this change. Going ahead without it unless told otherwise. → decided: add `--retag` now
  - OPTION: leave it out — matches the intent's Outcome and Affected; retagging stays on the bare-id path
  - OPTION: add `--retag` now — every action besides filing gets a flag; it widens the scope past what the intent describes
  - WHY: the intent asks this only as an open question, and its Outcome names only `--retire`.
- [x] D3 (builder round 2, default): When `--retag` turns a `[bug]` into an `[idea]`, drop its `Severity:` and `Introduced by:` lines and keep `Paths:` and `Theme:`. Going ahead unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: drop the bug-only lines — an idea carries no severity, and nothing would count it as a bug; anyone who had confirmed `Introduced by:` loses that record
  - OPTION: keep every line — nothing is lost; the idea is left holding lines only a bug uses
  - WHY: the skill already says only that an idea becoming a bug gains its `Severity:` line; the reverse is the matching rule.
- [x] D4 (builder round 2, default): `--retag` refuses a `[nit]` ("never retagged: say so and stop"). Going ahead unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: refuse a nit — matches today's retag text, which covers only bug↔idea (or `[seed]`)
  - OPTION: allow a nit to become an idea or bug — more flexible, but it widens retagging past what the skill does today
  - WHY: the existing Retag bullet names only bug↔idea, and D2 asked for a flag, not new retag paths.
