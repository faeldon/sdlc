# 729-autopilot-keeps-to-its-budget-and-ends-cleanly — entries

## [2026-12-31-6] [nit] have `run_records.cost()` share the parsing of `costs.jsonl` with `factory.costs_of()`

Left undone by 729-autopilot-keeps-to-its-budget-and-ends-cleanly, filed as a nit when it landed: `factory.run_cost()` and `run_records.cost()` still each parse `runs/costs.jsonl`; `factory.costs_of()` now takes the bytes, so the board's copy could read a commit's file the same way if it ever needs to.
See .sdlc/work/729-autopilot-keeps-to-its-budget-and-ends-cleanly/notes.md in its commit.

Theme: cleanup
Paths: plugins/factory/scripts/factory.py, scripts/run_records.py
Cost: S
Value: low
Raised by: 729-autopilot-keeps-to-its-budget-and-ends-cleanly
