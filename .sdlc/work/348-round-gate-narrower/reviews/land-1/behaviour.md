VERDICT: PASS

## Notes

**End-to-end path**
- `SDLC_CHANGED=docs/REFERENCE.md` picked 20 files. Each one is in `ALWAYS`, names `REFERENCE.md`, or (only `test_board.py`) lists it. None of `test_train.py`, `test_land.py`, `test_archive.py`, `test_factory_loop.py` or `test_autopilot.py` is among them.
- `tests/test_round_tests.py` gave 69 passed on the rebased tree.
- The full suite is the landing gate's record, `build/land-1.gate.md`: PASS on `./check.sh`, exit 0. I did not run it again.

**Edits made in a scratch clone** (74 test files)
- A code edit to `retro.py`'s `_spec_band` picked 14 files, with neither `test_train.py` nor `test_land.py`. A code edit to `_lean_out`, which the retro command reads, picked both.
- A docstring or comment edit to `factory.py`'s `cmd_verdicts` picked 28 files, against 40 for a code edit. That is the cap of 27 plus `test_round_tests.py`, already decided in D1 and D2.
- A comment-only edit just above `_spec_band` counts as prose-only for it. It picked 23 files, including `test_train.py` and `test_land.py`, which is more than the 14 for a code edit. Both call `inspect.getsource`, and R9 says any test that reads source runs on a prose-only change. This follows the spec and only widens the pick, so it is not a CHANGE.
- The probe's `_spec_band docstring` row (13 files) edited nothing, because the function has no docstring. My verdict does not rest on that row.

**Checks and settled points**
- The change folder has no `checks.md`, so there was no acceptance check to read.
- I did not raise D3 or D4 again.

## Evidence

$ SDLC_CHANGED=docs/REFERENCE.md SDLC_FORK=b4d62d2ae6d5104eac79f1d44f6c006c30dca8c0 uv run --quiet --script .sdlc/round-tests.py
$ uv run --group dev pytest tests/test_round_tests.py -q -p no:cacheprovider
$ uv run --quiet --group dev python <tmp>/tmp.odfzWLrqJ8/probe.py <tmp>/tmp.odfzWLrqJ8/c
$ uv run --quiet --group dev python "${TMPDIR}probe348b.py" <tmp>/tmp.odfzWLrqJ8/c
$ grep -n "inspect.getsource" tests/test_train.py tests/test_land.py
