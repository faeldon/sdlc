
**Open questions I answered**

- **Is the architecture test slow because of the test or because of the code?** The code doesn't settle it, but the test is the likelier cause. It calls the whole `retro()` over 40 changes and 200 files, and asserts only `architecture`. The design has the test call `_architecture()` directly with a smaller history. If the profile then blames `_architecture()` itself, the test goes under `## Over the line` and the code cost becomes a seed. The code itself doesn't change (`tests/test_retro.py` 2224; `scripts/retro.py` 4003, 4190).
- **Should this wait for 336 or the hold-module seed?** No. 336 touches only `tests/test_round_tests.py`, which isn't in this change. The hold-module seed's register entry (2026-12-11-10) names `test_train.py` and `test_land.py`, not `test_factory.py`, and it isn't opened. `test_factory.py` stays in scope and `depends_on` stays `[]`.
- **Nits:** the intent names none, so none are taken in, and the spec has no `Nits taken in:` line.

**Left for you**

- **Where the slow-test line sits.** I set it at 10 s, measured alone and serially, with nothing else running. Your other choices:
  - 15 s alone: easier to meet, but may need little or no work if the six already run near that alone.
  - 30 s under `-n auto`, as 310 did: almost free to meet, and it measures how loaded the machine was more than the tests.
  - A share of the suite: steadier across machines, but harder to check with no one present.
  
  Your choice changes R1's number and the check's threshold.
- **A drifted file that is confirmed correct.** The spec says it still gets a real edit (its module docstring brought up to date) so that `retro` stops calling it drifted. Your other option is to leave such files untouched and accept that they stay in `retro`'s drifted list. Then R3 would list only the files actually changed, and the Outcome's "no longer drifted" would hold only for those.
- **Notes for kept tests.** With 379 tests in the ten files, the spec gives each file one line covering its kept tests, and a row only for each test rewritten, merged or deleted. If you want a row for every test, R4's check would need the full list from the base.
