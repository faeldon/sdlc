The landing failures are fixed and the full gate now passes: 6564 tests passed with 76 skipped, ruff is clean, and both plugins validate.

**Cause:** 429 added a function called `_names(finding, bug_text, bug_id, change)` to `scripts/retro.py`, which the bugs code calls. This change's `_names(snapshot, kind)`, defined later in the same file, replaced it. That produced the `TypeError` and the failures in `test_bugs.py` and `test_retro.py`.

**What I changed**
- In `scripts/retro.py` I renamed this change's helper to `_kind_names()` and updated its three call sites in `_overlaps()` and `harness_figures()`. 429's `_names()` is untouched. No other top-level name in the file is defined twice.
- `.sdlc/setup.json` is regenerated with `sdlc.py record`, this time without the guard refusing it.

I ran no git command, and edited nothing else.

## Evidence

```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_bugs.py tests/test_retro.py tests/test_harness.py
$ uv run --quiet --script scripts/sdlc.py record
$ uv run --group dev pytest -q tests/test_defaults.py
$ uv run --group dev ruff check scripts/retro.py
$ uv run --group dev ruff format --check scripts/retro.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 431
```
