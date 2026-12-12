Both kept changes and the nit are done: the per-version split is now described everywhere as what it is, the plugin version at close. The cost tests and the doc tests pass, and lint is clean. What gets computed is unchanged; only the wording and one test changed.

**Kept changes**
- **C1 (code):** the docstrings of `_plugin_version()`, `_cost()` and `_cost_text()` now say "the version at close". A change that spanned an upgrade counts under the later version, and `mixed` only comes from a line naming several versions, which close never writes. The "only partly ran on" promise is gone. In the report, the heading is now "By plugin version at close:", the column is "Plugin at close", and the fallback line ends "plugin version at close". The tests check those new strings.
- **C2 (docs):** the `per_version` sentence in `docs/REFERENCE.md` (*Retrospectives*) now uses the reviewer's wording. The description of the *Cost* section says "by plugin version at close", and I rewrapped the paragraph's lines that had run past the column limit.

**Nit:** the test data now has a Tier 1 change on 1.10.0 alongside the `mixed` and `unrecorded` ones. The first test checks that Tier 1's order is `1.10.0`, `mixed`, `unrecorded`, and the report test checks the table's row order. The ordering check passed as soon as I wrote it, so the sorting code was already right and only lacked a test. The heading change failed until the code was updated.

The landed changes with dollars now include one more Tier 1 change, so Tier 1's expected `per_change` became n 3, median 0.5, total 1.5.

There is no `plan.md` for this Tier 1 change, and nothing was added to `notes.md`.

- BUILT: D1: the split is by the plugin version at close, and the docstrings, report heading, column and REFERENCE.md all say so
- BUILT: D2: REFERENCE.md and `_plugin_version()`'s docstring say it is the version at close, that a change spanning an upgrade counts under the later version, and that `mixed` only comes from a line close doesn't write
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_retro.py -k "plugin_version or cost or pillar_sections"
$ uv run --group dev ruff check scripts/retro.py tests/test_retro.py && uv run --group dev ruff format --check scripts/retro.py tests/test_retro.py
$ uv run --group dev pytest -q -n auto tests/test_defaults.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_nothing_local.py
