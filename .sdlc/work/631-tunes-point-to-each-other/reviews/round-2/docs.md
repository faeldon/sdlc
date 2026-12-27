VERDICT: PASS

Both changes kept last round were made. `_core` in `tuning.py` now counts a row as measured only when `value` is not None, `"unmeasured"` is absent and `n` is an int of at least `TUNE_FEW`, and it keeps the `few` check as an extra. The module docstring says the same and notes that `sdlc.py tune` marks no row `few`. The tests were reworked as asked, but I read only the diff and didn't open `tests/test_factory_tune.py` or run it. The docs claims in `docs/REFERENCE.md`, `plugins/factory/README.md` and `docs/FEATURES.md` match the code.

## Notes
- NIT: docs/FEATURES.md:126: the tune entry is long, and the new clause could be a separate sentence. {docs S low}
- Done well: the README and `REFERENCE.md` each point to the other tune skill from where the keys are named, and `tuning.py`'s docstring records the `core`, `core_why` and `measured` contract.
- Read: the diff for `docs/FEATURES.md`, `docs/REFERENCE.md`, `plugins/factory/README.md` and `tuning.py`. I ran no commands beyond `git diff`. I didn't open `AGENTS.md`, `README.md` or `docs/CONTRIBUTING.md` this round, and the diff shows no edits to them.
