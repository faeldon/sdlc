A path through the symlink now keeps its trailing `/`, so it is marked exactly like the direct path. The 10 test files that cover `_placeholders()` pass (1125 tests) and ruff is clean. I didn't run the full suite; the script's gate runs after this report.

**KEPT, behaviour: trailing `/` dropped on a path through the symlink**
- **Cause:** `PATH_TOKEN_RE` stops at a `*`, so in `ls <link>/repo/*.py` the matched path was `<link>/repo/`. Resolving it lost the `/`, which gave `<path-to-clone>*.py`.
- **Fix:** `_through_links()` now keeps a trailing `/` when the matched text had one. The same change is in `factory.py` and in its copy in `scripts/factory_records.py`, and both docstrings say so.
- **Test:** `test_a_main_checkout_through_a_symlink_is_marked` now checks `ls {}/*.py && ls {}/src/ && cd {}/ && cd {}` three ways:
  - The direct path must give `<path-to-clone>/*.py`, `<path-to-clone>/src/`, `<path-to-clone>/` and `<path-to-clone>`.
  - The linked path must give the same result in both copies.
  - Before the fix it failed with `ls <path-to-clone>*.py && ls <path-to-clone>/src && cd <path-to-clone> && cd <path-to-clone>`, as the reviewer found.

`plan.md` now notes the kept `/`. Nothing was left in `notes.md`. No new decisions this round; the `[default]` on keeping `EXIT_RE` still stands.

## Evidence

$ uv run --group dev pytest -q tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev pytest -q -n 6 tests/test_evidence_record.py tests/test_factory_gate.py tests/test_hand_gate.py tests/test_land.py tests/test_modules.py tests/test_sdlc.py tests/test_windows.py tests/test_prompts.py tests/test_factory_agent.py tests/test_nothing_local.py
