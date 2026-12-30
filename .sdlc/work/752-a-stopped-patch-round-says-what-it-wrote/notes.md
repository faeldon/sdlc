# Notes

- [x] `factory.cost_rows()` still reads `runs/costs.jsonl` itself, as text, keeping every dict row, → seed: 2026-12-31-13
  one with no string `session` included, for `purpose_of()`. Folding it into
  `run_records.parse_costs()` would drop such rows and change what `purpose_of()` counts, so it is
  left for a change that settles whether a row with no session should count there.
