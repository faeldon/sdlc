VERDICT: PASS

## Notes

Every change kept for the test reviewer last round (R14's assertion, R3's listing cases, R8, R9, R10 and R11) is made, as are the R5 nit and the fixes for the code and behaviour findings. Each has a test that would fail without it, judging by reading the tests against the selector. I didn't mutate any code to show it.

- NIT: tests/test_round_tests.py:988: no listing case wraps a listed name in `sorted(...)` or `list(...)` (`for d in sorted((ROOT / "skills").iterdir())`), so emptying `WRAPPERS` in `_folders()` looks like it would fail no test; add that shape to `WIDE_LISTERS` {tests S med}
- NIT: tests/test_round_tests.py:808: `_arguments()` is only tried with a positional argument (and, on this repo, a parameter passed on); add a `_md(root=ROOT)` case to `LISTERS` for the keyword branch {tests S low}

**Well covered**
- `LISTERS` and `NOT_LISTERS` pair each listing form with misses, including the root-only `glob` and the `tmp_path` helper.
- `DOC_READERS` has a case for every call in `DOC_CALLS` and `READ_CALLS`, with readers that only mention those names as negatives.
- The nested-docstring test includes a code edit as its positive control.

**Decisions:** D1 and D2 already record `PROSE_CAP = 27`, so I haven't raised it again.

**Checks:** the change has no `checks.md`.

**The run**
- `build/round-2.gate.md` records `Verdict: PASS`, `Command: ./round-check.sh`, `Scope: round`, `Exit: 0`, `Seconds: 679.8` and `Tree: unchanged`. Its 80-line tail holds only the validate output, so it shows no test count.
- I ran `PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider` on eleven named tests in `tests/test_round_tests.py`, the new and changed ones plus the R12 cap: `12 passed in 68.97s` (one test is parametrized twice).
