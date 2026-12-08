DECISION: READY

**Why**
The one change the round-1 code review kept (the helper check missed fixtures requested as parameters) was fixed, all three round-2 reviewers pass, and the round-2 gate is green. The reviewers found code and tests for the intent's local outcomes, and there is no `decisions.md`. Whether CI's Windows job on `main` goes green can only be seen after landing.

**Open items**
- None unresolved. The code reviewer's pre-existing `cost()` fault is recorded in `notes.md` and disposed of below.

**Decisions to confirm**
- None: the change has no `decisions.md` and no open default.

**For the person at ship**
- Look first at `scripts/factory_records.py`:
  - `_text_or_empty()` now serves the file-or-empty readers.
  - `card_reading()` and `confirmed_defaults()` now read past a byte in `decisions.md` that won't decode.
  - `open_ledger()` and `vouched_in()` stay strict on purpose, each with a comment saying why.
- Then look at `_helper_findings()` in `tests/test_windows.py`. It follows a portable test into its own file and `conftest.py`, including requested and `autouse=True` fixtures.
- Most of the rest of the diff is test helpers gaining `encoding=`, `errors=` or `newline=`.
- After landing and publishing, check that CI's Windows job is green. Reviewers only stood in for Windows with an ISO8859-1 locale.
- I found no change to a published interface.

- IMPACT: patch — a stray byte in `decisions.md` no longer raises out of a board card, and the rest is test fixes with nothing new to do or learn.

- UNDONE: `factory_records.py`'s `cost()` reads `runs/costs.jsonl` strictly, with no `try`, so a byte that won't decode raises out of `card_reading()`. It is file-or-None, not file-or-empty, and is pinned in behaviour to `factory.py`'s `run_cost()`, so it stayed out of 315. → dropped: the same fault as the `pre-existing:` item, which is filed as a bug
- UNDONE: The helper check follows a portable test into its own file and `conftest.py` only (the Approach's reach). A helper imported from another module is not followed. → dropped: this is the reach the intent's Approach chose, and the one cross-test-module import I found (`test_evidence_record.py` from `test_prompts`) is used only by code that isn't marked portable
- UNDONE: pre-existing: [correctness] scripts/factory_records.py:824: `cost()` reads `runs/costs.jsonl` strictly with no `try`, so a byte that won't decode raises `UnicodeDecodeError` out of `card_reading()`. The build's `notes.md` records it too. → bug: low: scripts/factory_records.py: A byte that won't decode in runs/costs.jsonl raises out of card_reading()
