VERDICT: PASS

## Notes

No Critical or Required findings, and no nits.

**The fix you asked for**
- **`spec_running()`:** its read of `runs/costs.jsonl` now goes through `_text_or_empty()`, with the same behaviour as before. Its other two reads are not file-or-empty reads: a missing sessions file returns `None`, and the ledger is read only when the draft also exists. Leaving them as they were is right. `test_factory_records_reads_file_or_empty_through_one_helper` would fail if the old conditional read came back.
- **`_land_round`:** it reads no files, and its four writes already named `encoding="utf-8"`. What they lacked was `newline="\n"`, which is now added. The builder's report says this plainly, so you can see the change differs from the wording of your request.

**The whole diff**
- I compared each changed test file's syntax tree with the base, ignoring `encoding`, `errors` and `newline`. Only `test_sdlc.py`, `test_modules.py` and `test_windows.py` differ.
- In `test_sdlc.py`, `_git()` swaps `text=True` for `encoding="utf-8", errors="replace"`, which is still text mode. The other differences are the new tests and the new helper check.
- No `newline=` landed on a read or a binary call.
- The diff of `test_windows.py` against the new base is the change's own additions and edits. I saw nothing from the base lost in resolving its conflict.

**Done well:** the strict readers that stay separate each say why, and the stray-byte test covers `card_reading()`, `confirmed_defaults()` and `reading()` together.

**What I ran**
- `uv run --group dev pytest -q -n 4 tests/test_windows.py tests/test_modules.py tests/test_board.py -k "encoding or helper or stray_byte or file_or_empty or spec_running or specif"`: 180 passed.
- I read `build/land-3.gate.md`, which records GATE: PASS for `./check.sh`. I did not run the gate.
