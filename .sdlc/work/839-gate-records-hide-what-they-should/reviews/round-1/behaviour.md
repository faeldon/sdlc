VERDICT: PASS

## Notes
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- The intent is Tier 1 and names no end-to-end command. I ran the closest paths the change's own tests cover: the cleaner itself, the hand gate, the bisect's failing-test reader, parking, the landing's older-record scan, and the module bindings.
- I did not run a full hand gate or a factory run in a scratch repo by hand. The named tests cover those paths.
- Decision D1 (builder's default, leaving `runs/parked.md` out of the older-record scan) is unanswered. It is a scope call the intent leaves open and the builder defaulted it, so I raise nothing on it.

## Evidence
I read `build/round-1.gate.md`. It records `GATE: PASS` for `./check.sh --round --remote`, exit 0, so I did not rerun the gate.

I loaded `scripts/run_records.py` by path and ran its cleaner, `redacted()`, on sample text with a repo pattern, `INTERNAL-\d+`.
- `assert token == 'abc'` became `assert token == <redacted>`. The value is hidden and `==` is kept.
- `tests/test_x.py::TestSecret::test_y FAILED` kept its test name.
- `password: hunter2` became `password: <redacted>`.
- The repo pattern match became `<redacted>`.
- Cleaning the cleaned text again gave identical text, so the cleaner is idempotent.

I ran `tests/test_hand_gate.py`, `test_failed_gate.py`, `test_land_checks.py`, `test_factory_park.py`, `test_evidence_record.py` and `test_modules.py`, with 2 workers. All passed. No failure was shown.
