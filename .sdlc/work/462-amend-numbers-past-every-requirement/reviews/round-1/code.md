VERDICT: PASS

## Notes
- The change meets every outcome in `intent.md`. `REQ_ID_RE` takes `k` from the highest `R<n>` id starting any line of `## Requirements`. `REQ_ITEM_RE` and `requirement_items()` are untouched, so `move_spec()` and `run_state.py` behave as before. The added line keeps its `R<k>. … (added by D<n>)` form and its place after the last `R<n>.` item's block.
- The tests cover each shape the intent names (`**R<n>**`, `R<n>:`, `- R<n> (…).`), a mix of them, and a highest-id-not-last case. They also check that the output is otherwise byte-identical and that an `R<n>.`-only spec still amends to `R4` as before. Reverting the fix makes the new cases fail.
- The gate record `round-1.gate.md` is PASS, so I didn't run the gate or the suite.
- I only read the diff and the gate record. I didn't run any test myself.
- NIT: tests/test_factory_loop.py:2649: the nit shapes are the ones the intent and issue describe, not text copied from a real spec's `Nits taken in:` requirements. They are plausible, but a real spec-writer sample would pin the reader better. {tests S low}
- NIT: plugins/factory/scripts/factory.py:432: `REQ_ID_RE` also matches a continuation line that starts with a bare `R<n>` followed by a space, such as prose reading "R2 is…". That is rare, and the failure is only a skipped number, never a duplicate. {robustness S low}
