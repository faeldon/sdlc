CALL: 2 fault 691-landing-tests-split-by-subject
FAILURE: gate 691-landing-tests-split-by-subject/build/land-1.gate.md attempt 1
RULING: FAULT 691-landing-tests-split-by-subject
WHY: the red is in 691's `tests/test_train_gate.py`, whose `_patched` helper was moved from `tests/test_train.py` before 733 changed the base's copy to write reviewer replies as `agent` does, so the patch round never takes them; 739 edits nothing in the factory
EVIDENCE: tests/test_train_gate.py:768: AssertionError
EVIDENCE: FAILED tests/test_train_gate.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive] - AssertionError: {'change': '002-bb', 'round': 1, 'next': 'review', 'why': None, ...}
OUTCOME: acted, bisect skipped
