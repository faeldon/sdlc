VERDICT: PASS

## Notes

Nothing in the diff makes `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` false, and I have no nits.

- **The landing fix:** `spec_running()` now reads `runs/costs.jsonl` through `_text_or_empty()`, with the same encoding, error handling and empty-file result as before. `_land_round`'s four writes now pass `newline="\n"`. No doc names either read or write.
- **Windows rules:** `AGENTS.md`'s *The scripts run on Windows* section still holds. The new check on portable tests' helpers is explained in the docstrings of `_helper_findings()` and its test, so it needs no new doc line.
- **CI description:** `docs/CONTRIBUTING.md`'s account of the Windows job running the `portable` tests is unchanged by this diff.
- **Done well:** `_text_or_empty()`'s docstring says when a reader should keep its own strict read, and `open_ledger()` and `vouched_in()` each say why beside theirs.

**Read:**
- `intent.md`, `plan.md`, `decisions.md`, `build/land-2.md`, `build/land-3.md` and the round-2 docs review. There is no `spec.md`, as this is a Tier 1 change.
- The diff's file list, and the full diff of `scripts/factory_records.py`, `tests/conftest.py`, `tests/test_land.py`, `tests/test_modules.py` and `tests/test_windows.py`. I did not read the other test files' diffs.
- `AGENTS.md` as loaded in context. I searched all four docs for encoding, Windows, `portable` and `factory_records` terms, and reread only the matching sections of `AGENTS.md` and `docs/CONTRIBUTING.md`.
- I ran no tests and not the gate.
