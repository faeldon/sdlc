DECISION: READY

**Why:** All five round-1 reviewers returned PASS, and the round gate is green. The change is a pure move of the hold and wait seam into `holding.py`. The one blocking decision, D1, is ticked: the person chose to lower `TOP` to 11. The only open items are two minor findings that the reviewers dispositioned `minor`, and one `- [ ]` line in `notes.md`.

**Open items:**
- None. F1 (test.md) and F2 (docs.md) are nits and are already `minor` in `findings.md`.

**Decisions to confirm:**
- D1 is ticked (`→ decided: lower TOP to 11`). It is the person's own word, so it isn't open.
- No open defaults.

**For the person at ship:**
- Look first at `plugins/factory/scripts/holding.py`. Check that the moved functions are unchanged and that every name that stays is read as `factory.<name>`.
- Then look at the loader in `factory.py` and at the five `factory.holding.<name>` reads in `landing.py`'s `released_by()`.
- `tests/test_factory.py` was renamed whole to `tests/test_holding.py`. The `TOP` change from 12 to 11 in `.sdlc/function-heat.py` is the person's D1 answer.
- No published interface is touched. Core's pinned copies, the command names and the record formats are all unchanged.

- IMPACT: none — nothing anyone receives changed: it is an internal refactor of the factory's script layout, and the only other edit is a heat-indicator setting of this repo's own.

- UNDONE: `factory.py` binds `SINCE_RE` and `FENCE_RE` twice each; the later binding is the one in force, which `held_record()` and `_md_spans()` read as `factory.<name>`. Unchanged here (spec, *Never*); worth a seed of its own. → seed: Remove the duplicate SINCE_RE and FENCE_RE bindings in factory.py
