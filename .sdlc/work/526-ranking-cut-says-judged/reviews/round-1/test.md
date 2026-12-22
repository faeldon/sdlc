VERDICT: PASS

## Notes

The intent is Tier 1, so there is no `spec.md`, `plan.md` or `checks.md`. I mapped the intent's Outcome to tests:

- **Judged seeds past the cut are counted:** `test_a_cut_ranking_says_how_many_it_hides_were_judged` asserts the whole last line. It puts 3 judged seeds above the cut and 4 below, so counting every seed gives 7 and fails. Without the change there is no note, so it fails then too.
- **The boundary:** in the same test, seed 21 is judged, so a slice that starts one seed late gives 3 and fails. In `test_a_long_ranking_never_hides_the_bounds`, seeds 1–20 are all judged, so a slice that starts one seed early prints a note and fails the unchanged-line assertion.
- **None judged past the cut:** `test_a_long_ranking_never_hides_the_bounds` asserts the line exactly as before. Its data change (the 10 cut seeds are now `named`) is what this form needs, and it keeps the test's earlier assertions.
- **20 seeds or fewer:** the existing "20 seeds are shown whole" assertion still covers it.
- **Hash and `lines` unchanged:** the same test still checks both, and `--begin` with that hash.

The gate record (`build/round-1.gate.md`, `./check.sh --round`, `Scope: round`) shows PASS with exit 0 and the tree unchanged. The 80 lines it keeps don't include a test count.

I ran `uv run --group dev pytest -q tests/test_autopilot.py::test_a_cut_ranking_says_how_many_it_hides_were_judged tests/test_autopilot.py::test_a_long_ranking_never_hides_the_bounds`: 2 passed.
