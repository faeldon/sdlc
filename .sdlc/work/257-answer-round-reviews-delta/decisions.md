# Decisions

- [x] D1 (builder round 1, default): Is a round past 5 changed paths reviewed in full? (`ANSWER_DELTA_PATHS = 5`, a constant, as the spec set it.) Going ahead with 5 unless told otherwise. → settled by the approver: The spec sets the narrowing bound as a constant, `ANSWER_DELTA_PATHS = 5` beside `GATE_FIXES` (spec.md line 163), and R-line 58 tests it. It is an internal review-scope threshold with no config key, no published interface and no cost commitment. Round 2's code and test reviews passed it.
  - OPTION: 5 — narrows small answers; any wider answer gets every reviewer
  - OPTION: 10 — narrows more answer rounds and saves more; a broad answer is read by fewer reviewers
  - OPTION: a config key — each host tunes it; adds config surface the intent didn't ask for
  - WHY: the spec's choice, with no data yet; a constant keeps `drift` and setup untouched
- [x] D2 (builder round 1, default): Does a gate fix added to an answer's round send it back to the full list? Going ahead with yes, the full list. → settled by the approver: The spec's design note (spec.md around line 250) sends a gate fix back to the full list, following the intent's "doubt means the full list" rule. Round 2's code and test reviews passed it, and it errs toward more review.
  - OPTION: full list — a fix is the builder's own new work, and when in doubt the full list runs
  - OPTION: keep narrowing — saves the cost when an answer goes red at the gate; the report's parts must then be tracked
  - WHY: the spec's choice, matching the intent's rule that doubt means the full list
