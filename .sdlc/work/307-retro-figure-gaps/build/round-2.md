Both kept changes are fixed. The tests they touch pass, and the gate hasn't been rerun yet.

- **test: the "nested definitions aside" rule (R16).** I added a nested `def early(): return 1` followed by `s["after_def"]` to `KINDS_SCANNED`, before any real exit, and put `after_def` in `EVERY_RUN`. The test failed as the reviewer said: the read came out `branch`, and so did every unconditional read after it. `_exits()` in `scripts/retro.py` now returns False when the statement is itself a definition. `tests/test_surface.py` passes (24).
- **docs: what a hand spec's `Sdlc-Spec` line holds.** I replaced the sentence in `docs/REFERENCE.md` with the reviewer's wording. A `/sdlc:spec` spec the factory never built gets `requirements` and `model`, plus drift when its intent has `spec_hash:`. One the factory built gets the run's own fields and no drift. The `mark-spec` sentences still follow it. `scripts/metrics.py`'s docstring now says the same. I didn't widen the fallback, so the `notes.md` item about factory-built hand specs stays open.

Nothing changed in `plan.md`, which already describes what was built.

- PERSON: R7: run the paid `run-cases` for the `spec` skill's case now that its text changed, and check it passes. The maintainer.

## Evidence

$ uv run --group dev pytest -q tests/test_surface.py
$ uv run --group dev pytest -q -n 4 tests/test_surface.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_modules.py
$ uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
