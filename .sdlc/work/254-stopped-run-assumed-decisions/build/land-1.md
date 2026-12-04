I resolved all four conflict hunks in `scripts/sdlc.py`. Each was in the `ship_question` and `cmd_ship_question` area. Both sides had added to the same spots, so I kept both. The conflict markers are gone, and `tests/test_base_ci.py` and `tests/test_findings.py` pass (94 tests). I did not run the full suite.

**What I kept from each side**
- **`ship_question` signature:** it now takes `rounds` (from the train's earlier change that adds ship's review rounds, 251) and then `assumed` and `changed` (254). Callers that pass positionally still work, since `rounds` stays where it was.
- **`ship_question` body:** the `--changed` check from 254 runs first. It refuses a name that isn't an open default in the ledger. Then `_question_head(findings or [], rounds)` takes 251's rounds argument, so both behaviours apply.
- **`cmd_ship_question` docstring:** it now describes both the review rounds and the open defaults, and says `changed` names the defaults the person changed.
- **`cmd_ship_question` call:** it passes 251's `question_rounds(...)` argument, followed by 254's list of open-default ids and `changed`.

I changed no other file and added no behaviour.

I noticed nothing else to flag.

## Evidence

$ grep -c '^<<<<<<<\|^>>>>>>>' scripts/sdlc.py
$ uv run --group dev pytest -q tests/test_base_ci.py tests/test_findings.py
