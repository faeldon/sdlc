DECISION: READY

**Why:** The change meets the intent's outcomes. `amend_spec()` now takes `k` from the highest `R<n>` id in any shape in `## Requirements`. `REQ_ITEM_RE` and `requirement_items()` are unchanged, so `move` and `run_state.py` behave as before. All three round-1 reviewers returned PASS, and the gate is green. The new tests cover each shape and a highest-id-not-last case. They also keep the output for a spec of `R<n>.` items alone as it was. The code reviewer says reverting the fix makes the new cases fail.

**Open items:** None. The reviewers raised only three NITs, none a CHANGE:
- `tests/test_factory_loop.py:2649`: the test shapes come from the issue, not from a real spec-writer sample (code).
- `factory.py:432`: `REQ_ID_RE` can match prose that starts a line with a bare `R<n> `. The only effect is a skipped number, never a duplicate (code).
- `plugins/factory/README.md:839`: `<k>` could be worded as "one past the highest `R<n>` id" (docs).

None of these would stop a later run.

**Decisions to confirm:** None. There is no `decisions.md`, so no blocking or default decisions are open.

**For the person at ship:**
- Look first at `amend_spec()` and `REQ_ID_RE` in `plugins/factory/scripts/factory.py`, then the new amend tests in `tests/test_factory_loop.py`.
- The change touches no published interface, no secret and no destructive operation. The `R<k>. … (added by D<n>)` output form is unchanged.
- I read the reviews and the gate record. I ran nothing myself.

- IMPACT: patch — a spec that mixes `R<n>.` requirements with nit-style ones now gets a unique number from `amend`, where it used to get a duplicate. Nothing anyone receives changes in shape.

**Undone items:** `notes.md` doesn't exist, so there are no unticked items to dispose of.
