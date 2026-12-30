# Decisions

- [x] D1 (builder round 1, default): Put a comment with no id last among comments of the same creation time, not last overall? Going ahead with last among its time unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: last among its time — keeps `view()`'s time-first order; only ties move
  - OPTION: last overall — what `_newest()` did before; moves `view()`'s order for an id-less comment much further
  - WHY: the intent's order is creation time first, and only GitHub's tie between equal times needs the id
  - REASON: spec
- [x] D2 (builder round 1, finding): The Outcome's "`runs/costs.jsonl` is parsed in one place" isn't fully met. The board's and the factory's cost totals share `parse_costs()`, but `factory.cost_rows()` (rows for `purpose_of()`) still parses the file separately. It is in `notes.md`. → decided: seen at landing
