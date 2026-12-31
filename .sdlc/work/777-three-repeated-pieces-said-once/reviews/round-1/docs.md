VERDICT: PASS

## Notes
- No CHANGE lines. I grepped the four named docs and the factory README for `cost_rows`, `parse_costs`, `built_after_raise`, `_renamed`, `renumber` and `supersedes D`. None of them describes the functions this diff changes.
- The only hit is `plugins/factory/README.md:1220`, which says `(supersedes D2)` belongs on a default and that the ledger ticks D2 as superseded. That is still true. The diff removes the parsing of those words on the line that raised a decision, not the ledger behaviour.
- The behaviour the diff changes (a damaged costs line is skipped, a row with no `session` is left out) is described only in docstrings. `cost_rows()`, `built_after_raise()` and the new `_ids_renamed()` have updated docstrings, and `_ids_renamed()`'s names both of its callers.
- Well done: the docstrings were updated in the same diff, and the shared helper's docstring names both callers, so a later reader can find them.
- Read: the intent, the diff of `closing.py` and `factory.py`, and the grep above over AGENTS.md, README.md, docs/ and the factory README. I read only the stat for `land_record.py`, `run_records.py` and the tests. Nothing in them is a doc.
