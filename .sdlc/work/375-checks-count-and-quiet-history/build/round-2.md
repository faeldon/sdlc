I fixed the one kept line from round 1: `docs/REFERENCE.md` now says only blocks that ran 2 seconds or more add to the machine history. The doc tests I reran all pass.

- **KEPT (docs, `docs/REFERENCE.md:319`):** the measured-fit paragraph now reads "every measured block that held 2 seconds or more adds the cores it used to `sdlc-factory-machine-history.jsonl`". That matches `_use_end()` and the factory README. No test pins that sentence; a search of `tests/` for "every measured block" found nothing.

**Tests run:** the four doc test files that check `docs/REFERENCE.md` and the shipped docs. `test_factory_docs.py`, `test_defaults.py`, `test_feature_map.py` and `test_surface.py` gave 207 passed.

`plan.md` is unchanged, since this edit is the README change it already describes, made in one more doc. Nothing new went into `notes.md`, and I raised no new decisions this round.

## Evidence

$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_factory_docs.py tests/test_defaults.py tests/test_feature_map.py tests/test_surface.py
