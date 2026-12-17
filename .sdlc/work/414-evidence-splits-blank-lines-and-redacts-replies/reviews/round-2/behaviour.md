VERDICT: PASS

Both README changes kept from round 1 are in `plugins/factory/README.md`, and the code backs what they say.

- **Line 959:** the `[evidence] redact` comment now reads "…in a record's commands, output and whys, and in the filed reply".
- **Line 1029:** the "can be edited out by hand" sentence is gone. It now reads "The reply the record sits beside is filed with each match written the same way, and `defuse` rewrites one filed before the rule."
- **Code:** `_host_redacted()` is applied to the filed reply (`factory.py:9421`), and `cmd_defuse` applies it too (`factory.py:5064`).
- **Tests:** `tests/test_evidence_record.py` passes, 77 tests.

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- I didn't run the gate again. The round's gate record is `build/round-2.gate.md`.

## Evidence
```
$ uv run --group dev pytest tests/test_evidence_record.py -q -n 2
$ grep -n "_host_redacted\|def cmd_defuse" plugins/factory/scripts/*.py
```
