VERDICT: PASS

The change is small and matches the intent.

- **Code:** `scripts/board.py:1462` handles a stopped landing whose `after` equals `run_records.BEGIN_AFTER`. It quotes the stop's first problem. With no problem recorded, it falls back to begin's own way on. It adds `, then /sdlc-factory:land NNN` unless the problem already names that landing. Every other stopped landing keeps its old wording.
- **Test:** `test_a_change_left_out_at_begin_names_its_own_way_on` runs at both the `test` and `shipped` stages. It covers all four cases:
  - a problem that already names the landing;
  - no problem recorded;
  - a problem that names no landing;
  - a stop at another step, which keeps `by hand`.
- **Landing resolution:** the one conflict, in `docs/REFERENCE.md`, is resolved cleanly. The train-patches paragraph from main is kept, and 601's added clause sits after "`/sdlc:close` after;". The record shows no conflict markers left.
- **Gate:** the round-1 gate record (`Scope: round`, `./check.sh --round --remote`) shows `Verdict: PASS`. I did not run any tests.

## Notes
- D1 to D3 are already settled in `decisions.md`: the card opens with `the landing stopped at begin:`, and its punctuation differs from the need's, which swaps commas for semicolons.
- NIT: docs/REFERENCE.md:1750: the added clause makes that sentence long. The docs reviewer owns whether it still reads well. {docs S low}
- Done well: the begin stop is told apart by the `after` value the stop already records, not a new field. The test also covers the fallback and the "problem already names the landing" case.
