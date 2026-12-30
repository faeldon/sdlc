# Decisions

- [x] D1 (builder round 1, default): Show who raised a replaced default in the ledger's own words (`raised by security round 1`) rather than reworded (`the security reviewer in round 1`)? Going ahead with the ledger's words. → settled by the approver: The intent's Outcome and the -70 Approach bullet both say to use "the ledger's own words" for who raised a replaced default, and the build shows `replaces D2, raised by code round 2; D1, raised by security round 1`. The README paragraph and `test_an_assumed_default_names_each_line_it_replaced` back it. It is a wording choice, not scope, policy or cost.
  - OPTION: the ledger's words — exactly what `decisions.md` holds, for every source, builder and approver included; reads a little terse
  - OPTION: reworded per role — reads as prose; needs a mapping for every source, and `builder round 2` has no natural "reviewer" form
  - WHY: the intent asks for "the ledger's own words for who raised it"
  - REASON: spec
  - SHOWN AT LANDING
- [x] D2 (code round 1, default): The intent asks for "the ledger's own words" for who raised a replaced default, and the builder showed `raised by security round 1`. I agree and don't override it. → decided: the assumed default, confirmed
  - OPTION: the ledger's words — matches the intent and works for every source, builder and approver included
  - OPTION: reworded per role — reads as prose but needs a mapping for every source
  - WHY: the intent says to use the ledger's own words
  - REASON: spec
