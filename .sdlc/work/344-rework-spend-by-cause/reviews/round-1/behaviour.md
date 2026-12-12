VERDICT: PASS

The end-to-end path does what the spec says on this repo's real history. `retro --report` shows the `Rework by cause:` line right after the waste share, and a `rework by cause` coverage line.

The latest reading gave these figures:

| Cause | Dollars | Rounds | Runs |
|---|---|---|---|
| test | $4.003 | 3 | 16 |
| answer | $1.2214 | 2 | 9 |
| code | $1.2152 | 2 | 11 |
| docs | $0.5046 | 1 | 5 |

- **Sums:** the causes add up to `waste.parts.rework` exactly, at $6.9442 and 44.7169 minutes.
- **Coverage:** `n` is 3, with 3 of 3 changes measured.
- **No writes:** `git status` was the same before and after `retro --insights`.

## Notes

- **Checks:** the change folder has no `checks.md`, so there is no acceptance check to predict.
- **Suite:** the gate record `build/round-1.gate.md` is `GATE: PASS`, on attempt 2 with `Scope: round`. I didn't run the gate or the whole suite.
- **Full `retro` JSON:** I didn't run plain `sdlc.py retro`, because this repo's `retro.test_times` runs the whole suite. I used `retro --insights`, which runs no host command and carries the same `cost.waste` block. The spec's look at real data from the main checkout is still the person's.
- **History moved during the review:** my first report run covered 4 changes, with rework at $3.9167. Later runs covered 6, at $6.9442. The causes added up to the rework part in both readings.
- **Earlier evidence:** this reply doesn't rest on the scratch fixture script `mk.py`, so I didn't run it again or cite it. The three-way split is covered by `test_shares_add_to_the_runs_cost_by_largest_remainder`. What I took from `.sdlc/config.toml` and `scripts/retro.py` is named here in prose.
- **Edge seen by reading, not run:** R7 counts a round only for a share above zero. `_rework_causes()` in `scripts/retro.py` also counts a round whose dollar and minute shares are both zero, which needs a run with neither dollars nor a duration. It doesn't affect the figures above, and I'm not asking for a change.
- **Open defaults:** D1 and D2 in `decisions.md` are left for the person.

## Evidence

$ uv run --quiet --script scripts/sdlc.py retro --report

$ python3 /tmp/behav344.nYGrhi/lines.py

$ python3 /tmp/behav344.nYGrhi/sum.py

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py -k "rework or cost or waste or greys_a_thin_headline or row_counts_in_one_part or largest_remainder"

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py::test_an_answer_or_direction_run_counts_wholly_under_its_cause tests/test_retro.py::test_a_later_rounds_review_is_shared_by_the_runs_that_sent_it_back

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py
