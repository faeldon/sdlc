I made the one kept change and both nits. The two nits each got a test first, and I watched those tests fail before the fix. The targeted tests (8) and the touched test files (829) pass, and ruff is clean. Nothing is committed.

The evidence was refused because the targeted test command had been chained after an AGENTS.md edit in the same call, so it never appeared as a run of its own. I reran it alone; nothing else changed.

## Kept change
- **docs: AGENTS.md, "The factory" paragraph.** The list of stops a run mends now includes "an ESCALATE with no reason the script reads (`NO_REASON`, `unreasoned()`)". The same sentence notes that a `- ESCALATED:` line in one pair of backticks is read unwrapped (`unwrapped()`, copied in `factory_records.py` and pinned). Rewrapping the paragraph also fixed three lines that went past 100 columns, which `test_agents_md_fits_100_columns` caught.

## Nits
- **code: `run_state.py`.** `unreasoned()` now strips each line before looking for `RECONSIDER`, as `factory.py`'s `reconsider_section()` does. New case: `test_an_escalate_with_one_look_reason_is_done[reconsider-trailing-space]`. Before the fix, a heading with trailing spaces stopped the run instead of being done.
- **security: `landing.py`.** `_ship_args()` now passes each path joined to its flag (`--add=PATH`, `--leave=PATH`).
  - New test, `test_land_leaves_a_stray_whose_name_starts_with_a_dash`. Before the fix it failed with ship's own error, `argument --leave: expected one argument`, so the landing stopped. Now it commits and lists `-x.lock` in `left`.
  - The `_flags` helper in `tests/test_land.py` now reads the joined form.

## Records
- `plan.md` notes the joined-flag form.
- No new `notes.md` items; the one from round 1 stands.
- No new decisions this round. D1, my default on the rerun-after-failed-commit flags, is unchanged.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory_loop.py tests/test_land.py -k "trailing or dash or leaves_a_stray or escalate_with or snapshot_refuses"
$ uv run --group dev pytest -q -n 6 tests/test_factory_loop.py tests/test_land.py tests/test_modules.py tests/test_factory_docs.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_skills.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
