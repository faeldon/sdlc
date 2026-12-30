# Decisions

- [x] D1 (builder round 1, default): A base tip whose config won't parse makes the factory's land-check refuse before its question, where 452 R3 had it show a `commands` warning on the batch. Going ahead with the refusal unless told otherwise. → settled by the approver: The spec settles it. The intent asks for a refusal before any write. Its Constraints require the factory's copy (`landing.through_pr()`) to be checked and kept in step. The change's own broken config stays a warning, so only the base-tip half of 452 R3 changes. The code and tests show this: `pr_refusals()` refuses before the question and `test_land_pr.py` has an `_unparsable` case.
  - OPTION: refuse at land-check — the person is never asked to approve a landing that close will refuse; it replaces the base-tip half of 452 R3 (a change's own broken config is still a warning, unchanged)
  - OPTION: keep the warning — 452 R3 stays as it was; the question is asked and approved, then `land --close` stops on close's refusal after ship's commit
  - WHY: the intent asks for a refusal before any write, and asking a question whose yes can only fail wastes the person's approval
  - REASON: spec
