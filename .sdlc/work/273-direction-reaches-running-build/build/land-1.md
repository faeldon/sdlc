All eight files are resolved and the three tests files I ran pass (223 tests). I didn't run the full suite or `check`. Both sides were kept everywhere, so nothing from 272 or 273 was dropped.

**Per file:**
- **`prompts/common.md`, `prompts/decided.md`, `prompts/review.md`:** I kept 272's `versions` / `version` section and 273's `direction` / `again` / `directed` section side by side. Each file now has both sections.
- **`README.md` (steps table):** I kept 272's `handback` row and `done | test` row, and added 273's `direct` row between them. I did not take 273's `done | build, then test` wording, because the `handback` step now carries that hand-back.
- **`run_state.py` docstring:** it names `runs/edited.md` and the vouched answered records from 272, plus 273's vouched directed records.
- **`run_state.py` code:** I kept both `_docs_at` (272) and `_reanswered` (273) as separate functions.
- **`factory.py` `STEPS`:** `"parked", "handback", "direct", "done", "stop"`.
- **`factory.py` `PROMPT_PARTS`:**
  - `common` has `direction` plus the `versions` part.
  - `review` has `answered` plus `versions`.
  - `arbitrate` has 273's `directed` added to its own parts.
  - `rework` has `docs` and nothing of 273's.
  - `approve` has 273's `directed` added.
  - `decided` has `version`, `reviews` and `again`.
- **`factory.py` task prompt:** `prompt_refusal` also checks the `decided` prompt when `state.get("again")` is set. The builder prompt gets the `versions` text first, then 273's `direction_text`, then `check_line`. The docstring describes both.
- **`AGENTS.md`:** the `verdicts` sentence names `runs/edited.md` (272) and the answered and directed round records (273).
- **`tests/test_factory_decisions.py`:** I kept 272's block and 273's block, one after the other.

I didn't check the README's `done` row or the `direct` step against 273's spec beyond reading the diff.

## Evidence

$ grep -rn -E '^(<<<<<<<|=======|>>>>>>>)' AGENTS.md plugins tests
$ uv run --group dev ruff format --check plugins tests
$ uv run --group dev ruff check plugins tests
$ uv run --group dev pytest -q -n auto tests/test_factory_decisions.py tests/test_factory_park.py tests/test_modules.py
