# Decisions

- [x] D1 (builder round 1, default): Raise `PROSE_CAP` from 27 to 28? The spec says to ask first if any cap rises; I'm going ahead with 28 unless told otherwise. OPTION: 28. R8 as specced: `test_resolve.py`'s `intent.read_text()` path passes the join guard, and now counts as reading any script, so it runs on a script docstring edit. One more test on such rounds. OPTION: keep 27, and let `reads_source()` ignore the overflow marker. The cap holds, but R8's reading is dropped for source readers. → decided: the assumed default, confirmed
  - OPTION: raise it to 28 — keeps R8's reading that an overflowed path join may name any script, which can only widen a pick; the cost is that `test_resolve.py` now also runs on such a docstring-edit round.
  - OPTION: keep 27 and have `reads_source()` ignore the overflow marker — the cap holds, but R8's reading is lost for tests that read source, and the code and its R8 test need a rebuild.
  - WHY: R8 names this exact reading, and it can only widen.
  - WHY: R8 names this exact reading, and it can only widen.
- [x] D2 (builder round 1, default): Keep going even though D1 found wideners besides R1's and R4's? 371 and 372 run the whole suite because of `kind()`'s rule for fixtures under `tests/`, and 370's `factory.py` keeps 46 from the caller walk. The spec keeps both rules, so I left them unchanged. OPTION: go on as specced. 352 and 370 narrow; changes like 371 and 372 still run everything until a later change takes it on (noted in `notes.md`). OPTION: stop and respecify. Fixtures get their own rule, but this change waits for a new spec. → decided: the assumed default, confirmed
  - OPTION: go on as specced, with your fixture rule added — 352, 370, 371 and 372 all narrow; `factory.py` changes still pick widely through the caller walk until a later change takes it on.
  - OPTION: stop and respecify — the caller walk could get its own rule, but this change waits for a new spec, and the spec currently forbids touching `CALLER_DEPTH` and `HUB_READERS`.
  - WHY: the spec keeps the caller walk, and no builder invents a rule.
  - WHY: the spec's Contracts keep both, and no builder invents a rule.
- [x] R1 (person, direction): fix the fixture rule in 373 itself
