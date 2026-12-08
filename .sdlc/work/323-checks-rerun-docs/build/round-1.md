I made all five edits and left them uncommitted. Before the edits, all four acceptance checks in `checks.md` failed. After them, all four pass, along with 835 tests in the docs, skills and land files.

**Plan.** The Approach touches five files, so I wrote `plan.md` even though the change is Tier 1. Its work order is: write the checks, see each one fail, make one edit per outcome, then run the tests that read these files. The build followed it, so it needed no updates.

**What changed**
- **`factory.py`, `_run_check()`'s docstring:** it now calls the function "the one function that runs a host's check and build". It names `open-seed`'s worktree setup (`_run_setup()`) and `shots()`'s `[ui] serve` and `[ui] shoot` as the script's other host commands. No code changed. Nit 2026-12-08-16 needed no edit: `landing.py`'s header already used these words, so the two now agree.
- **`docs/FEATURES.md`:** the `checks.md` entry now says ship reruns each block before it commits, and the factory landing reruns it through `factory.py accept`, before its commit and again as stacked.
- **`guide/process.md`:** the Acceptance bullet says the same for a factory change. The heading is unchanged and nothing went into `.sdlc/SDLC.md`. After the edit, `sdlc.py drift` flagged the changed guide. I ran `sdlc.py record` to rewrite `.sdlc/setup.json`, and drift now reports nothing.
- **Land skill:** its fullest question now says "its slow gate run once at the tip, its failed, inconclusive or skipped skills' cases approved as shown", matching `land_question()`.

**Tests.** No behaviour changed, so nothing new went into the suite. `checks.md` has four acceptance checks, one for each outcome. My first version of the docstring check looked for a lowercase "the host's", but the docstring's sentence starts with a capital, so it failed even after the edit. I changed it to look for a phrase whose case can't vary, and it passes now.

**Tests run**
- `tests/test_feature_map.py`, `tests/test_defaults.py`, `tests/test_skills.py` and `tests/test_land.py`: 835 passed.
- ruff check and format check on `factory.py`: clean.

Nothing is left in `notes.md`.

- UNTESTABLE: none

No decisions raised.

## Evidence

$ uv run --quiet --script scripts/sdlc.py accept 323
$ uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_defaults.py tests/test_skills.py tests/test_land.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py
$ uv run --quiet --script scripts/sdlc.py record
