- KEPT: code: C1: plugins/factory/scripts/landing.py:1142: an unread finding raises the landing's `open` signal, worded as a decision still open or assumed, which it isn't; count only decision lines there, give findings their own wording, and add a landing test
- KEPT: code: C2: plugins/factory/scripts/landing.py:720: `escalation_lines()` lists a finding as one of the approver's reasons (`not cleared`, or `decided:` once ticked); skip findings, fix the docstring and add a test
- KEPT: test: C3: tests/test_factory_loop.py: `test_an_open_finding_stops_nothing` never asserts that a finding was filed, so it passes with no finding at all and can't prove R7
- KEPT: test: C4: tests/test_machine.py: no test checks that a command held by `cmd_command_run()` keeps `AGENT_SESSION_ENV`, so removing `**session_marker()` there would go unnoticed
- KEPT: docs: C5: docs/REFERENCE.md:915: the board paragraph's Needs you list leaves out open findings, including that a READY change with one sits there rather than under Ready

## Notes

- **What I ran:** only `git status`, `git diff`, `grep` and file reads. I ran no tests and not the gate. `build/round-1.gate.md` records a PASS for `./round-check.sh` (scope: round).
- **The untouched-file list (C1, C2, C4):** `landing.py` and `tests/test_machine.py` aren't in the diff, but none of these three is a pre-existing problem.
  - C1 and C2 come from this change. It adds `finding` as a ledger kind, and `read_ledger()` reports an unticked finding as `open` and `current`. `land_signals()` and `escalation_lines()` were never updated to leave it out, although R7 says a finding is never a reason.
  - C4 is a missing test for a line this change adds to `factory.py`.
- **C3:** I settled this by reading the test. It asserts only `next`, `pending`, `assumed` and `problems`, and all of them hold with an empty ledger.
- **C4:** the R4 test in `tests/test_factory_agent.py` covers `_claude()`, `_run_unheld()` and `tell`'s refusal, but not the held path.
- **C1, for the builder:** `land_parts()` has no part that shows a finding. If the landing should still ask about an unread one, the new signal's wording should name its `D<n>`, as C1 suggests.
