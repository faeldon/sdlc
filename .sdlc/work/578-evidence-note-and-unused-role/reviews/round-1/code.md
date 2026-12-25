VERDICT: PASS

The change does what the intent asks, and I found nothing that needs rework.

- **`_wrong()`:** it now takes `(text, run)`. Its only caller, in `_judged()`, matches. `_judged()` keeps its own `role`. A grep finds no other caller.
- **`EVIDENCE_NOTE`:** the middle sentence now says a builder's or resolver's reply cites commands that the script checks against the record's last run of each. It also says a behaviour reviewer's record is judged alone, by what it ran. The rest of the note is unchanged.
- **Citation judging:** the diff touches only the signature, one call and a docstring, so no citation is judged differently.
- **Gate:** `build/round-1.gate.md` shows the round-scope gate passed on attempt 1 (`./check.sh --round --remote`, exit 0). I did not run the gate or any test myself.
- **Tests:** the intent allows a test change only where a test pins the note's words, and no test does. The old wording appears only in `tests/fixtures/evidence-*.evidence.md`. Those are records the tests read, not text they compare against the constant.

## Notes
- NIT: plugins/factory/scripts/evidence.py:190: the note is one long run-on sentence with a `;`. Splitting it into two sentences would read more easily. {style S low}
- Done well: the change is tightly scoped, and the new note matches what 563 did.
