# 752-a-stopped-patch-round-says-what-it-wrote — entries

Retire 2026-12-31-1: taken in by 752-a-stopped-patch-round-says-what-it-wrote
Retire 2026-12-31-6: taken in by 752-a-stopped-patch-round-says-what-it-wrote

## [2026-12-31-13] [idea] Fold `factory.cost_rows()` into `run_records.parse_costs()`, settling whether a cost row with no session counts in `purpose_of()`

Left undone by 752-a-stopped-patch-round-says-what-it-wrote, carried forward when it landed: `factory.cost_rows()` still reads `runs/costs.jsonl` itself, as text, keeping every dict row, one with no string `session` included, for `purpose_of()`. Folding it into `run_records.parse_costs()` would drop such rows and change what `purpose_of()` counts, so it is left for a change that settles whether a row with no session should count there.
See .sdlc/work/752-a-stopped-patch-round-says-what-it-wrote/notes.md in its commit.
Raised 2026-12-31.

## [2026-12-31-14] [nit] `cost_rows()` still parses `runs/costs.jsonl` itself, so "parsed in one place" isn't fully met.

Raised by the code review of 752-a-stopped-patch-round-says-what-it-wrote, round 1: `plugins/factory/scripts/factory.py`: `cost_rows()` still parses `runs/costs.jsonl` itself, so "parsed in one place" isn't fully met. The builder raised this as D2. It could build on `parse_costs()["rows"]`

Theme: refactor
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 752-a-stopped-patch-round-says-what-it-wrote (correctness)
