VERDICT: PASS

All four requirements from the intent have code and a test that would fail without it. I didn't run any tests myself; I relied on the gate record (`build/round-1.gate.md`: PASS).

- **Empty line reads as no line.** `serves_of()` returns None for a missing line, `serves: []` and a bare `serves:`.
  - Its three call sites use it: `load_change()`, `_change_record()` and `artifact_gaps()`.
  - The `serves: empty` branch in `serves_errors()` is gone, and nothing can reach it any more.
  - `retro.py` needed no change. It reads `serves` only from those records, so `unlinked` follows (`c["serves"] is None`).
- **Ship, sync and close still refuse it.** With a product doc, `artifact_gaps()` gives the missing line's gap for `[]` and a bare line. `test_an_empty_serves_line_is_the_missing_lines_gap` pins that, and pins no gap without a product doc.
- **Existing readings are unchanged.** `none`, outcome lists, unknown ids and `none` mixed with outcomes read as before.
- **Tests.**
  - `vet`: `test_sdlc.py` has the vet case rows plus the new no-product-doc test.
  - `needs_of()`: a new test shows a building change with `[]` or a bare line has no `serves` need and is not in Needs you.
  - Retro: `[]` and a bare line count under `unlinked`, never `none`.
  - Factory: `serving_clause("[]", …)` is `serving no outcome`.

## Notes
- NIT: docs/REFERENCE.md:1417: the added sentence leaves one line far over the file's wrap width. Re-wrap the paragraph. {style S low}
- Done well: the change is one small helper that removes a special case, and the new tests cover both spellings, with and without a product doc.
- No tests or commands were run by me. I read the diff, the plan and the gate record.
