# Decisions

- [x] D1 (builder round 1, default): Count a rework link against the reworked (earlier) change's approval, not the one that fixed it? Going ahead with the reworked change, as the intent proposes, unless told otherwise. → settled by the approver: The intent's Approach step 3 counts each link under its reworked change's class or version. The code reviewer's walk-through found the build does this, and `test_rework_links_are_split_by_the_reworked_change_s_approval` pins it.
  - OPTION: reworked change — it is the landing that let the fault through; links to changes older than the window still count against today's denominator, as the unsplit `per_change` already does
  - OPTION: reworking change — denominators line up with the window exactly; but it says nothing about which approval let faults through
  - WHY: the Outcome's wording and the point of the split
  - REASON: spec
- [x] D2 (builder round 1, default): Keep `shipped` and `unrecorded` as two classes? Going ahead with two unless told otherwise. → settled by the approver: The intent's Constraints keep `shipped` and `unrecorded` apart ("never guessed"). `_approval()` and `APPROVALS` give five classes, and the behaviour reviewer saw all five in the output.
  - OPTION: two classes — a hand ship stays apart from a change with no record, as the intent's Constraints ask
  - OPTION: one `hand` bucket — matches the autonomy counts' `shipped`; but it hides missing records among real hand ships
  - WHY: the Constraints say "never guessed"
  - REASON: spec
- [x] D3 (builder round 1, default): Leave the scorecard without an auto-approved escape-rate row for now? Going ahead without one unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: no row yet — the split is in the report; the scorecard waits until a window has enough auto landings to read
  - OPTION: add a row now — visible at a glance; but it rests on a small `n` and changes the scorecard the next retrospective reads back as `last`
  - WHY: the Outcome asks for the report's tables, not the scorecard
  - REASON: scope
