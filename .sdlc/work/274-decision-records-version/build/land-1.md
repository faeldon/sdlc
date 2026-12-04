Both conflicts are resolved by keeping both sides, and the two test files pass.

**`tests/test_prompts.py`**
- The `PROSE` tuple conflicted because each side added entries at the end.
- I kept the earlier changes' `"This is the docs-only round"` (from 271 in the stack).
- I kept 274's three entries: `"approved these versions in decisions.md"`, `"build from that version, and name it"` and `"don't name the version the person approved"`.

**`tests/test_factory_decisions.py`**
- Both sides appended at the end of the file.
- I kept 262's reconsider-note tests (`RECONSIDER_NOTE`, the three tests and the `reconsider_look` parametrized test) unchanged.
- After them I kept all of 274's version tests (`_write_ledger`, `VERSIONED`, the R1/R2/R3/R6/R9 tests). I added two blank lines between the two blocks.

I changed no other file and noticed nothing else to flag.

## Evidence

$ grep -n -E '^(<<<<<<<|=======|>>>>>>>)' tests/test_factory_decisions.py tests/test_prompts.py; sed -n 1790,1800p tests/test_factory_decisions.py; uv run --group dev ruff format --check tests/test_factory_decisions.py tests/test_prompts.py
$ uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_prompts.py
