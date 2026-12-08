# Notes

> What the build of 315 noticed on the way that is not this change's to do.

## Left for later

- [x] `factory_records.py`'s `cost()` reads `runs/costs.jsonl` strictly, with no `try`, so a byte → dropped: the same fault as the `pre-existing:` item, which is filed as a bug
  that won't decode raises out of `card_reading()`. It is file-or-None, not file-or-empty, and
  is pinned in behaviour to `factory.py`'s `run_cost()`, so it stayed out of 315.
- [x] The helper check follows a portable test into its own file and `conftest.py` only (the → dropped: this is the reach the intent's Approach chose, and the one cross-test-module import I found (`test_evidence_record.py` from `test_prompts`) is used only by code that isn't marked portable
  Approach's reach). A helper imported from another module is not followed.

- [x] pre-existing: [correctness] scripts/factory_records.py:824: `cost()` reads `runs/costs.jsonl` strictly with no `try`, so a byte that won't decode raises `UnicodeDecodeError` out of `card_reading()`. The build's `notes.md` records it too. → bug: 2026-12-08-32
