VERDICT: PASS

## Notes
- Every outcome in the intent has code and a test that would fail without it.
  - **`none` findings:** `no_finding()` skips a `- FINDING:` whose text is `none` or empty, so `decisions` files no ledger line and `verdicts` lists none. `test_a_none_finding_files_nothing` covers `none`, `None.`, `- none`, empty and a backticked `NONE`. It also checks that a real finding beside them is still filed.
  - **Answered escalation reads as ready:** `ledger_refs()` and `reading()["refs"]` feed `needs_of()`. `test_an_escalation_on_answered_lines_is_ready` covers the board and `status` for a ticked `D1`, an open `D1` and a missing `D2`. The `needs_of` parametrised cases cover mixed ticked and open refs, a reconsider section, an unfiled look and a gate reason.
  - **Approver prompt:** `approver.md` says a ticked line is answered and is no reason to escalate.
- A ref counts as ticked only when its line is `[x]` and carries `→ decided:` (the person's or autopilot's). A line settled by the approver or superseded, and a missing line, still read as needing the person. That is the conservative choice.
- `verdicts` reads no new file. `refs` comes from the decision file and the ledger that `reading()` already read.
- NIT: `scripts/sdlc.py:7640-7643`: the `needs_of` docstring was reflowed by hand, and one line now holds only "the rules". Rewrap it. {style S low}
- I ran no tests. I read the gate record, `build/round-1.gate.md`, which is green: `./check.sh --round`, exit 0.
- The first shell call exited 75 (the machine's slots stayed short). I ran it again and it worked.
