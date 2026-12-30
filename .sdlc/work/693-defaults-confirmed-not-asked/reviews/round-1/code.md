VERDICT: PASS

I read the spec and the full diff of the core scripts. I ran 40 of the new decision tests, and they passed. The gate record is green and the evidence record doesn't contradict it. I didn't re-read every test file, the prompts or the docs in full.

## Notes
- Correctness: R1–R8 and R13–R18 each map to code, and I found nothing broken. `unfollowed_defaults()` gives a builder's own default as followed, and another role's as followed only once a later `BUILT` line exists. `uncarried()` and `land_signals()` both enforce it. `_dispose()` confirms only the ids `parts["assumed"]` lists.
- `overturned_reason()` takes a ticked, person-decided default and reads only its last indented line. A stray `OVERTURNED` line elsewhere is ignored, as R13 asks.
- `_see_settled()` is idempotent and runs only under `land --by person`. It marks only ids recorded at `--begin`, and only lines still settled.
- `run_records.py:1556`: R14 says an overturned line stays `changed` until a later builder report has a `- BUILT:` line. The code is stricter: it needs a done patch round that was sent that answer. Overturned calls are rebuilt in a patch round, so the effect matches the spec's design. The wording differs, though.
- Readability: `intent_closes()` and `_closes_items()` moved from `factory.py` to `landing.py`, because the sensitive/closes bar that used them was removed. That fits.
- `checks.md` holds the two prose checks (R9, R12), so those prompt and skill changes are covered without a suite test.
- Done well: the tests cover each case R3 lists, and the shared `OVERTURNED_RE` and `SHOWN_AT_LANDING` live in `run_records.py`, which both scripts load.
- Commands run: `pytest tests/test_factory_decisions.py -k "unfollowed or overturn or take or carried or confirm"`, 40 passed.
- NIT: `run_records.py:1556`: use the spec's wording, or note in the docstring that an overturned call is built only by a done patch round {docs S low}
