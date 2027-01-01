VERDICT: PASS

Both changes kept last round were made:
- `docs/REFERENCE.md:645` now says that `train --begin --by person` refuses each change the last recorded landing question didn't ask about, or every change when no record reads. It also says the refusal moves nothing and that a part of the batch still begins.
- `plugins/factory/README.md`: the new sentence now comes after "the yes approves them whole." and is wrapped.

The round-2 gate passed (`build/round-2.gate.md`).

## Notes
- NIT: docs/REFERENCE.md:646: the added text leaves the line "batch still begins, as `leave one out` leaves. It never falls back to proposing: an offer gone, another deploy or cleanup, or a fold stops" well past the wrap width. Rewrap the paragraph. {style S low}
- NIT: tests/train_driver.py:48: the docstring of `asked_about()` still breaks its line early at "A record whose batch", leaving a short line. Rewrap it. {style S low}
- The README nit from round 1 is fixed.
- Done well: the docs now say where the refusal applies and what a partial begin does.
- I ran no tests or commands beyond reading the diff, the gate record and the `train_driver.py` docstring.
