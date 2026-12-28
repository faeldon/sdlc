VERDICT: PASS

Every requirement has a test or a check that goes red when its code is removed, by the builder's break runs. I didn't redo those runs.

## Notes

- **R1–R3, R5, R6, R9, R13:** each is covered by a named test in `tests/test_impact_gate.py`. R3's 22 parametrized cases include a control that does narrow. R6 runs both as one process and under xdist, and its pair is an empty `--round` that the map didn't empty, which still exits 5.
- **R4:** `test_only_a_round_reads_the_map` runs one child per mode. The `[static]` case can't go red, because every id `--static` keeps is already never narrowed. The builder said so. The other three cases do fail when the narrowing is moved, so R4 is covered.
- **R7, R8:** these use a real child run of the hook and stand-ins for the suite run, so neither needs the coverage package. The record shows break runs for the import closure, the `__pycache__` mapping and the collection owner.
- **R10–R12:** the three tests in `tests/test_remote_gate.py` cover carrying only in round mode, a failed carry leaving the index as added, the shard matching `narrow()`, the split weights with the browser pin, and no time line for a narrowed file.
- **D1:** the builder weighs a narrowed file as today's weight times the share of its map-held tests' seconds that are kept. R11 says "kept tests' seconds". The builder logged this as a default decision, and the unit-mixing reason is sound. It isn't a test gap. The approver should see it, because it departs from R11's wording.
- **Checks:** I did not run either `checks.md` section.
  - *Nothing builds the map and nothing is added* reads sound and should pass. Its import filter accepts exactly the seven imports `tests/impact_gate.py` has. The `gate.yml`, `pyproject.toml` and `uv.lock` diff against the base comes out empty, and the check compares those paths against `$SDLC_BASE`. It leaves the tree unchanged.
  - *The docs name the map* greps each place for `impact_map.py build` or `impact-map.json`. Its two multi-line `grep -z` patterns are anchored to long phrases but allow any whitespace between words, so a rewrap won't break them.
- **Gate:** `round-1.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, scope round, exit 0).
- **Test run:** I ran `pytest -q -n 2 tests/test_impact_gate.py tests/test_round_gate.py tests/test_remote_gate.py` in the foreground, and it gave 245 passed.
- **Reader of agent-written text:** this change adds none, so that rule doesn't apply.

- NIT: tests/test_impact_gate.py:1: "no map" and "bad JSON" in `test_nothing_narrows_when` can only error, never fail an assertion, when `load()`'s `except` is removed. It still goes red, so this only affects how the failure reads. {tests S low}
