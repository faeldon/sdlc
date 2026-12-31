VERDICT: PASS

## Notes

I found nothing Critical or High. The change is a refactor of internal record handling. No user input, network response or model output reaches a new place, and it removes no control.

**Trust boundaries the diff touches**
- **`runs/costs.jsonl`** is written by the factory (`record_cost()`), and a person could edit or damage it by hand. `cost_rows()` now hands its bytes to `run_records.parse_costs()`. That parser already reads every line with `json.loads()` in a `try`, keeps only dicts whose `session` is a string, and counts the rest as unknown. So a damaged file can no longer stop an agent from starting with an uncaught `UnicodeDecodeError`, which was a small denial-of-service risk. The new behaviour is safer.
  - I checked the one caller that sits on a guard: `session_moves()`, the stop for a read-only agent whose worktree moved. It uses the rows only to fill the `RUNNING:` lines, and those name other sessions "never as the mover". Dropping a row with no `session` changes only that informational list. Before, such a row showed as `session None`. It never decides whether the stop fires.
  - `purpose_of()` and `trial.py` get the same rows minus the session-less ones, which the intent accepts.
- **Register id renaming** (`closing._ids_renamed()`, `_ids_named()`): the pattern is byte-for-byte the old one, with ids passed through `re.escape`. The only new path where `ids` could be empty is in `_ids_renamed`, and it returns the text unchanged (`if ids`), so the empty alternation `(?:)` never runs. `_ids_named(refused)` is reached only inside `if refused := …`, so it never gets an empty list.
  - `land_record` now calls it as `sdlc.closing._ids_renamed`, the binding AGENTS.md prescribes, and drops its now-unused `re` import.
  - How an id is chosen is untouched, so "a number is never given twice" still holds.
- **`built_after_raise()` and its copy `run_records._built_after_raise()`**: the round reports they read are the builder's own output, which is model output and untrusted. The change makes the match stricter. The raised line's text must now equal the ledger's text, `(supersedes D<n>)` included, rather than the text with those words taken off. A builder can't use this to mark an answer built that it couldn't mark before: it already controls the `- BUILT:` lines. Both copies stay in step, and the shared fixture in `tests/test_factory_decisions.py` covers the new D7 case.

**Not applicable:** authentication and authorization, secrets, dependencies, and destructive operations. The diff deletes, pushes or publishes nothing new, and it adds no dependency. No secrets appear in the code or the tests.

**What I checked**
- I read `intent.md`, the full diff and status, `parse_costs()`, `session_moves()`, `_branch_register_plan()`, and the new tests.
- The round-1 gate (`build/round-1.gate.md`, `./check.sh --round --remote`, Scope: round) is green. The record shows no test count: its output went to the session that ran the check.
- I ran no gate or tests myself. The change has no `decisions.md`, so there are no settled decisions to respect.

**What is done well:** the old fail-open/fail-crash split between the two cost parsers is gone, so one file read cannot both raise and be skipped. The rename helper keeps the one-pass replacement that stops an id just given from being replaced again.
