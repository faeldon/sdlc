The fault is 691's own. The red test is `test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive]` in `tests/test_train_gate.py`, a file only 691 edits. It fails inside the `_patched` helper that 691 moved there.

- **What's stale:** the base branch's copy of the same helper in `tests/test_train.py` changed after 691's split, under 733. It now writes each reviewer's reply "as `agent` writes it, for the build it read", through `factory.patch_round.review_build(...)`.
- **Why it fails:** 691's moved copy still writes the bare `verdict(...)` files. The patch round doesn't accept them as replies, so `patch-verdicts` still reports `next: review`.
- **Why not 739:** 739 touches only the close and register modules (`closing.py`, `land_change.py`, `register_github.py`) and their tests, nothing in the factory's patch round.
- **The patch:** bring 733's reply-writing into 691's `_patched`.

I don't add 747. It overlaps 691 on `tests/test_factory_agent.py`, `tests/test_land.py` and `tests/test_train_lifecycle.py`, and would hold up a change that is still being repaired.

RULING: FAULT 691-landing-tests-split-by-subject
WHY: the red is in 691's `tests/test_train_gate.py`, whose `_patched` helper was moved from `tests/test_train.py` before 733 changed the base's copy to write reviewer replies as `agent` does, so the patch round never takes them; 739 edits nothing in the factory
EVIDENCE: tests/test_train_gate.py:768: AssertionError
EVIDENCE: FAILED tests/test_train_gate.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive] - AssertionError: {'change': '002-bb', 'round': 1, 'next': 'review', 'why': None, ...}
