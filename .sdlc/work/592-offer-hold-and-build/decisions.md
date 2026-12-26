# Decisions

- [x] D1 (builder round 1, default): Let the short form's existing rule (`dialog_answers()`: the `yes…` answers, then `show the details`, then the rest, cut to four) pick which answer goes to typed. Going ahead unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: existing rule — a Tier 2 seed's `revise a requirement` and a Tier 1 seed's `change the tier` go to typed, as the intent recommended; for a change it's `no`, the same as with a `depends_on:` hold today
  - OPTION: special-case a change to type `change the reviewers or rounds`, as the intent's open question suggested — matches the intent, but needs a second ordering rule just for overlaps
  - WHY: one rule for every held question; `no` is already the answer a dismissed dialog gives
  - REASON: spec
- [x] D2 (builder round 1, default): Add a `⚠ ` line to the short form saying what the hold does and why the recommendation. Going ahead unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: add the line — the person sees the reason in the form they actually read
  - OPTION: reason only in `details` — smaller diff, but the `(Recommended)` label has no reason beside it unless the person opens the details
  - WHY: the intent says the recommendation is the script's; this line is where the person sees it
  - REASON: scope
