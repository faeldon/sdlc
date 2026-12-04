# Decisions

- [x] D1 (builder round 1, default): Word the refusal by the shape of the cited command, not by whether the session read that path with Read. Going ahead with shape unless told otherwise. → settled by the approver: The refusal is worded by the command's shape, as the intent's Constraints require (what passes and the record's format stay unchanged). Round 1's code and behaviour reviews both found the "if you read it with Read" wording correct either way and raised no counter-decision.
  - OPTION: by shape — no change to the evidence record's format; the wording says "if you read it with Read", so it stays true when the session never read the file either
  - OPTION: record Read calls — exact, but `session_calls()` keeps only Bash calls (the Approach assumed it already held Reads), so the record's format and its reader would both change
  - WHY: the change's constraints keep what passes and the record unchanged, and the hint is correct either way
- [x] D2 (builder round 1, default): Leave the builder's brief without the sentence (the intent's open question). Going ahead unless told otherwise. → settled by the approver: The builder's brief is left alone. This is the intent's own open question, no builder has hit the case, and the new refusal wording explains it for every role. Round 1's code review found this reasonable.
  - OPTION: leave it — no builder has hit this, and the new refusal wording already covers any role
  - OPTION: add it — matching briefs, but text added to fix something that has never happened
  - WHY: the refusal now explains the case for every role, so a builder that hits it is fixed in one mend
