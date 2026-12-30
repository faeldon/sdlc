# Decisions

- [x] D1 (builder round 1, default): Leave the two new modules out of `test_the_docs_point_to_the_new_modules` and check their docs pointers in a test of their own? Going ahead with that unless told otherwise. → settled by the approver: The intent's Approach keeps the push contract in `closing.py` and `tests/test_skills.py`, and AGENTS.md's push rule names `_propose_release()` and `_push_record()` on purpose. A separate `test_the_docs_point_to_the_landing_modules` therefore checks the pointers without breaking the old test's rule. The code reviewer read it and raised nothing, and the gate passes.
  - OPTION: a test of their own — AGENTS.md's push rules keep naming `_propose_release()`, `_push_record()` and the rest, which `test_skills.py` holds; the new modules escape the "AGENTS.md names none of their functions" half of the old test
  - OPTION: add them to the existing test — the same row the register modules have; AGENTS.md's push invariant would have to stop naming the functions `tests/test_skills.py` pins
  - WHY: the push rule names its callers on purpose, and the intent keeps the push contract where it is
