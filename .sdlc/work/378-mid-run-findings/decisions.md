# Decisions

- [x] D1 (builder round 1, default): Should `amend` put the new requirement after the last item's sub-bullets, not at `requirement_items()`'s last `end` as R12 says? Going ahead with after the sub-bullets. → settled by the approver: R12 says "right after the last item", and `requirement_items()` ends an item before its sub-bullets, so `amend_spec()` going past them keeps that item whole; `test_amend_adds_one_numbered_requirement_and_nothing_else` covers the sub-bullet case, and `plan.md` explains the choice.
  - OPTION: after the sub-bullets — a last requirement with sub-bullets (as R3 has) keeps them; the edit lands a few lines below the spec's wording
  - OPTION: at the last `end`, as worded — matches R12 exactly; the new item splits the last requirement from its own sub-bullets
  - WHY: R12 says "right after the last item", and an item's sub-bullets are part of it; `test_amend_adds_one_numbered_requirement_and_nothing_else` covers the sub-bullet case
- [x] D2 (builder round 1, default): Put R4's `child_env` test in `tests/test_autopilot.py`, not the `tests/test_factory.py` the spec names? Going ahead with test_autopilot.py. → settled by the approver: `tests/test_factory.py`, which the spec names, doesn't exist, and `test_child_env_strips_the_agent_session_marker` is in `tests/test_autopilot.py`, so R4 is still tested.
  - OPTION: tests/test_autopilot.py — sits beside the two `child_env` tests already there; departs from the file the spec names
  - OPTION: a new tests/test_factory.py — matches the spec; a one-test file that splits the `child_env` tests across two files
  - WHY: the spec names a file that doesn't exist, and the existing `child_env` tests live in test_autopilot.py
