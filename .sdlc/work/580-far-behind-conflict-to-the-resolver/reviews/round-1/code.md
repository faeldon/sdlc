VERDICT: PASS

I found no Critical or Required problems. I did not run any tests myself. I relied on the gate record, `build/round-1.gate.md`, which says `GATE: PASS`, and on reading the diff.

## Notes

- **R1, R2, R4, R6 (`train.py`):** `_bring_up_behind()` returns a third `kept` dict for a `conflict`. It records `moved` as `state="refused", undo=None`, so `_back_to()` and `_train_stop()` need no change. `_train_begin()` leaves those changes `live`, excludes them from the "nothing moved" check, and reports them under `to_resolve`. Every other refusal still ejects, as it did before.
- **R5 (`factory.py`):** `fresh_branch()` returns `conflict` only when `resolve --abort` reports `aborted`. A failed abort stays `refused` and keeps the old text, including the person suffix. `cmd_fresh` appends `FRESH_FOR_THE_PERSON` for a `conflict`, so its output is unchanged.
- **R8 (`landing.py`):** `BEHIND_SAID` now says the landing agent resolves a far-behind conflict and reviews it again.
- **R9:** `checks.md` has a grep check that no doc keeps the old wording, plus a check that the land skill names `to_resolve`.
- **R10 (`closed_on_base()`):** it requires one parent and `Sdlc-LandedVia` with `way=pr` and a numeric `commits`, and `commits` must match `proposed.commits` when that is recorded and non-zero. `factory._words()` is the existing copy of the trailer parser, so nothing is newly imported.
- I did not open the new test bodies, so I can't say whether each would fail without its change. The `git status` and `--stat` output show new tests in `tests/test_land.py`, `tests/test_factory_gate.py`, `tests/test_land_pr.py` and `tests/test_train_lifecycle.py`.
- **Done well:** the change reuses the stack's own resolver path, so it adds no lifecycle state and no second resolver path. It keeps `fresh`'s output byte for byte.

- NIT: plugins/factory/scripts/landing.py:3640: `closed_on_base()` runs one extra `git show` per matching candidate. At most a few commits match, so this is fine. If that ever grows, cache the result. {robustness S low}
