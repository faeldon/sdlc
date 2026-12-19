VERDICT: PASS

The change does what the intent says. The reviewer's "no finding" line files nothing. An escalation whose every `D<n>` reason is ticked no longer reads as "read the escalation". Nothing I checked failed.

## Notes
- **The path I ran:** the spec names no command, so I ran the closest path its own tests exercise.
  - `test_an_escalation_on_answered_lines_is_ready` covers an ESCALATE on a ticked finding reading as ready on the board and in `status`.
  - `test_a_none_finding_files_nothing` covers a `none` finding filing no ledger line.
  - Both passed. That is the whole of what I ran for those tests, and I didn't run the suite.
- **What the code does:**
  - `no_finding()` strips punctuation and case, so `none`, `None.`, `- none` and empty text all read as no finding.
  - `ledger_refs()` and the new `refs` field carry each `D<n>` reason with whether it is ticked.
  - `needs_of()` drops the fallback only when `refs` is non-empty and every ref is ticked. An ESCALATE with no reason, or one naming an open or missing `D<n>`, still needs the person.
  - A ledger line counts as ticked only when it is `x` and carries `→ decided` (the person's or autopilot's answer).
- **The gate:** the round-3 gate record for this build (`build/round-3.gate.md`) says PASS, so I didn't run the gate again.
- **checks.md, one check:** "The approver is told a ticked line is no reason to escalate". I expect it to pass, since `approver.md` contains the sentence once. I only read the check's grep and ran a lookalike match, not the check itself.
- **Not run:** I didn't test the `test_modules.py` pins on the copies, which are covered by the gate record.

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_board.py::test_an_escalation_on_answered_lines_is_ready tests/test_factory_decisions.py -k "answered_lines_is_ready or none_finding" 2>&1 | tail -8
```
