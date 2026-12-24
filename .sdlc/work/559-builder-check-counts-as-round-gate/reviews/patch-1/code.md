VERDICT: PASS

Patch round 1 is one line: `tests/test_land.py:2856` now expects `"source": None` in the whole attempt that `factory.read_gate_file` returns from `build/land-accept.md`. That matches the attempt dict at `scripts/run_records.py:3040`, where `source` comes after `bisects` and before `tail`. The whole-attempt comparison was the one red test in `build/land-3.gate.md`.

## Notes
- The round's new tracked diff is that line alone. The 89-file diff against the base tree comes from the rebase.
- I grepped `tests/` for `"bisects"`. The other hits are single-field comparisons or partial dicts, so no other test compares a whole attempt.
- Done well: the builder named the exact failing test and checked the other readers' tests for the same shape.
- I ran `tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict`, which passed (1 test). I didn't run the gate or the whole suite.
