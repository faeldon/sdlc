# Decisions

- [x] D1 (builder round 1, default): Accept a slow-gate answer as settled in any case and with spaces trimmed (`Done`, ` not needed `), not only the exact lowercase words. Going ahead with that unless told otherwise. → settled by the approver: The intent's Approach asks only for a match on exactly `done` or `not needed`. The plan settles case and spacing: it trims and lowercases because the decide skill may tick `Done`. The code follows `BEFORE_BUILD_SETTLED_RE`, which already ignores case, and the code reviewer agreed. Anything beyond the two words is still a changed answer, so it adds no scope, policy or interface.
  - OPTION: any case, trimmed — a tick written `Done` by hand still settles the step; any wording beyond the two options is still a changed answer
  - OPTION: exact lowercase only — follows the intent's "exactly" to the letter; `Done` would ask for a patch round
  - WHY: the existing landing-list rule (`BEFORE_BUILD_SETTLED_RE`) already ignores case, so the two readings agree
