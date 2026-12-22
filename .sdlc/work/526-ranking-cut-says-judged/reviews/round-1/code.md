VERDICT: PASS

## Notes

No Critical or Required findings, and no nits.

**Requirements against the diff** (Tier 1, so these are the intent's Outcome and Constraints):
- **Judged seeds past the cut:** `ranking_block()` counts only `ranking["lines"][RANKING_SHOWN:]` with `by == "judged"`. `read_ranking()` lowercases `by` and sorts the lines by place, so the count covers exactly the seeds the block leaves out. `test_a_cut_ranking_says_how_many_it_hides_were_judged` pins the line in full, and would fail without the change.
- **None judged past the cut:** the line is unchanged. `test_a_long_ranking_never_hides_the_bounds` pins it with its cut seeds now `named` and the shown ones `judged`.
- **Constraints:** the hash, `lines` and `--begin` are untouched, and the wording comes from `RANKED_BY["judged"]`.
- **`./check.sh` passes:** the gate record shows `PASS` for `./check.sh --round` (scope: round). The full check is left to the landing.

**Done well:** the new test puts judged seeds on both sides of the cut, so counting the whole ranking instead of the cut part would turn it red.

**Ran:**
- `uv run --group dev pytest -q tests/test_autopilot.py::test_a_cut_ranking_says_how_many_it_hides_were_judged tests/test_autopilot.py::test_a_long_ranking_never_hides_the_bounds`: 2 passed.
- My first command, which only read files, exited 75 because the machine's slots stayed short. It ran on the retry.
