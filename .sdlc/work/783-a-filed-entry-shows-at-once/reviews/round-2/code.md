VERDICT: PASS

The R1 rework is done as the person directed. `fresh()` now takes an issue off `wrote` once GitHub's list shows it exactly as the direct read does (or shows a closed issue as absent). An issue stays on `wrote` while the list still lags. It also stays on if it was written again during the read, because `_touched` records times to the microsecond and `fresh()` compares them. I traced the logic and found no defect. I did not run any tests. I took the gate's result from the builder's report, which says the second `factory.py check 783` passed. I did not open `build/round-2.gate.md` for the test count.

- NIT: scripts/trackers/github.py:1107: `issue()`'s docstring says "The register reads it three ways", but `fresh()` now reads it a fourth way, for each issue written in the last `REGISTER_EVERY` seconds (783). Add that one to the list {docs S med}
- NIT: tests/test_register_github.py:2905: `test_a_seed_given_back_shows_as_the_seed_at_once` runs without `FAKE_GH_LAG`, so it shows that `give_back()` now refreshes the copy, but not that its `_touched()` call does anything. Running it with the lag would show the issue is read directly after a give-back {tests S low}

## Notes
- Done well: the agreement rule is simple and covered both ways. One test shows an issue read no more once the list agrees, and one shows it read until the list catches up. A third shows a write made during a read stays on `wrote`. The builder also broke the code three ways to show these tests fail when it is wrong.
- Both round-1 nits still hold, so I raised them again word for word with their weights. Neither file was touched in round 2.
- The `FAKE_GH_FAIL=view` hook in `tests/fake_gh.py` is small and has a test that uses it.
