`pyproject.toml` is resolved. Only the `markers` list conflicted, and the file now has no conflict markers.

**What I kept**
- **From 670:** its reworded `real_processes` marker. It names `test_factory_seed.py` and `test_factory_spike.py` and says every marked test is named in `REAL_PROCESS_TESTS`. I dropped 669's older, unchanged copy of that line, because 670 reworded it.
- **From 669:** its new `real_gh` marker, added after `real_processes`.

The two changes edited different lines in intent, so nothing was lost from either spec.

I noticed nothing else to report.

## Evidence

- `grep -c` for conflict markers in `pyproject.toml` returned 0.
- `tomllib` loaded `pyproject.toml`, and `markers` has 7 entries.
- I ran no tests. The conflict was one line of marker text.
