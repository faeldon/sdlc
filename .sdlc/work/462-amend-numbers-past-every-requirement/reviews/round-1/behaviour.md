VERDICT: PASS

The spec's path works. `amend_spec()` now numbers the new requirement one past the highest `R<n>` id anywhere in `## Requirements`, whatever shape the item is written in.

## Notes
- The change has no `spec.md` (Tier 1), so I used the intent's Approach. It names no command to run, so I ran the closest path, the amend tests in `tests/test_factory_loop.py`. All 18 selected tests passed.
- The new test covers these shapes after `R<n>.` items:
  - `**R4**` with a nit tag.
  - `R4:`.
  - `- R4 (nit …).`
  - all three together.
  - a case where the highest id is not the last item (`**R9**`, then `R6)`).

  Each gets the next number past the highest. The output keeps today's `R<k>. … (added by D1)` form, placed after the last `R<n>.` item's block. A spec of `R<n>.` items alone gives the same output as before, `AMENDED_SPEC` at R4.
- `REQ_ID_RE` is new and used only by `amend_spec()`. `REQ_ITEM_RE` and `requirement_items()` are unchanged, so `move` and the readers in `run_state.py` behave as before.
- I read the gate record, `build/round-1.gate.md`. It is green, with `Scope: round`. I didn't rerun the gate or the full suite.
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- I didn't verify what happens when `## Requirements` holds no id the regex matches. `requirement_items()` returning a non-empty list guarantees at least one matching id, so `max(ids)` is safe.

## Evidence
```
$ uv run --group dev pytest tests/test_factory_loop.py -q -k amend -n 1
```
