# 315-encoding-on-windows — entries

## [2026-12-08-32] [bug] A byte that won't decode in runs/costs.jsonl raises out of card_reading()

Found by the review of 315-encoding-on-windows.
pre-existing: [correctness] scripts/factory_records.py:824: `cost()` reads `runs/costs.jsonl` strictly with no `try`, so a byte that won't decode raises `UnicodeDecodeError` out of `card_reading()`. The build's `notes.md` records it too.

Severity: low
Paths: scripts/factory_records.py
