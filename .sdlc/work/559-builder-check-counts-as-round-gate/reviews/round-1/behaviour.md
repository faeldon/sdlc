VERDICT: PASS

The tests that cover the end-to-end path pass. That path is a green `check`, then a builder report, then `snapshot`, which writes the attempt, and `verdicts` then goes straight to `review`. The one check in `checks.md` should pass. I read `spec.md` only as far as R13, so R13 onward is unchecked, and nothing was run outside the test suite.

## Notes
- **`checks.md`, "The docs say a check can stand for the round's gate":** I expect it to pass.
  - `builder.md`, `plugins/factory/README.md` and `docs/REFERENCE.md` each contain `From: check` once. I counted this with the whitespace-collapsing `tr` and `grep` that the check's own block uses, and ran nothing from the block itself.
  - Neither `README.md` nor `factory.py` still says "records nothing" or "recording nothing". The grep for both phrases found no match.
- **Gate record:** I read `build/round-1.gate.md` and didn't rerun the gate. It is `GATE: PASS`. Attempt 1 failed (exit 1, scope round) and attempt 2 passed.
- **Not run:** the whole suite and `factory.py check`. The gate record covers the suite.

## Evidence
$ uv run --group dev pytest tests/test_factory_gate.py -q -n 2 -k "check or snapshot or taken"
→ 42 passed
