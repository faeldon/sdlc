Both conflicts are resolved, with no markers left. `tests/test_status.py` and `tests/test_board.py` pass: 7 passed, and 561 passed with 68 skipped. I didn't run the full suite.

**`scripts/board.py`**, the docstring paragraph on `instructions` and `deploys`:
- **From the base side (485):** the `instructions` text, "ranked first, each with its `rank` and `check` (485)".
- **From 488:** the `deploys` text. It cites `deploys_of()` with 448 and 488, says each deploy's lock is tried read-only and never made, and says the card goes in Landing while its close runs the deploy and in the attention band otherwise. This replaces the older "Needs you" wording, which 488 supersedes.

**`tests/test_status.py`:**
- **From the base side:** `_ranked` and the two ranked-instruction tests.
- **From 488:** the `AT` and `TAIL` constants.
- **Dropped:** the `STEPS` constant. 488 removed it, along with every test that used it, and nothing else references it.

I noticed nothing else to flag.

## Evidence

```
$ uv run --group dev pytest -q tests/test_status.py
$ uv run --group dev pytest -q tests/test_board.py
```
