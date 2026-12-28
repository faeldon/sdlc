VERDICT: PASS

I found no CHANGE. The 594 and 588 ledgers now read built, and the targeted tests pass.

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- `decisions.md` holds D1 and D2, both builder defaults and still unanswered. They fall under the Outcome's "answered with an alternative reads unbuilt" and "named line still open" clauses. Both follow the Outcome and are consistent with the code: an echo of a changed or open builder line stays `kept` or unbuilt. I raise no decision.
- I didn't run the gate or the whole suite. `build/round-1.gate.md` records the round gate as PASS (`./check.sh --round --remote`, exit 0).
- `unbuilt_answers()` in `factory.py` and `run_records.unbuilt()` (a pinned copy) both apply the rule through `echoes_followed_builder()`. The docstrings are updated, and `tests/test_modules.py` and the decide skill and README were touched.
- I didn't call `ask --answered` itself. I exercised `run_records.unbuilt()`, which is the same rule applied to the ledger text. `factory.py`'s `unbuilt_answers()` runs the same test through the 14 tests I ran.

## Evidence
- **Targeted tests:** `pytest tests/test_factory_decisions.py -k "echo or builder or unbuilt" -n 2` gave 14 passed.
- **594's real ledger:** I extracted `decisions.md` from the parent of 594's `Close` commit (13d6dfd6) into a scratch directory. D2 there opens "(builder's D1, still open)" and was confirmed. The unmodified `HEAD` `run_records.py` returns `['D2']`. The changed one returns `[]`, so `ask --answered` would say `ship`.
- **588's real ledger:** I did the same for 588's pre-close ledger. `HEAD` returns `['D3']`, and the changed code returns `[]`.
- **Negative cases:** the new tests cover a reviewer default that names no line, one that names a builder line answered with an alternative, and one that names a line another reviewer raised. All pass.
