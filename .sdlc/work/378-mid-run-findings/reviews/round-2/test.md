VERDICT: PASS

## Notes

All five changes kept from last round were made, and all three nits handed to the builder were done.

- NIT: tests/test_factory_edits.py: no test fails if `person_chain()` drops its `change == folder.name` filter, which R3 names ("for this change") {tests S low}
- NIT: tests/test_autopilot.py: nothing covers `build_step` holding a reading whose `next` is `amend` with `AUTOPILOT_AMENDS` {tests S low}

**The kept changes**
- **`land_signals()` (`open` versus a finding):** `test_the_landing_reads_an_unread_finding_as_no_decision` asserts that the `open` signal is absent, the new wording and its `finding` kind are present, and both are gone once the finding is read. `test_every_signal_has_a_kind` now reaches the new kind.
- **`escalation_lines()`:** `test_an_escalation_never_lists_a_finding_as_its_reason` covers a finding both open and read.
- **`test_an_open_finding_stops_nothing`:** it now asserts that `findings` lists D1 at both `review` and `approve`, so it fails if findings aren't read.
- **The marker on a held command:** `test_a_held_command_keeps_the_agent_session_marker` reads the variable back from the command's own shell.
- **The docs change** at `docs/REFERENCE.md` isn't a test matter, so I didn't judge it here.

**Nits handed to the builder:** the mark test in `tests/test_retro.py` now includes an open and a read finding. The `tell --to D2` test now asserts `person_chain()` and the reported `words`.

**Checks in `checks.md`** (read, not run): I expect both sections, R17's doc tokens and R18's removed clause, to pass on this build and fail on a revert. Both join lines before grepping and leave the tree unchanged.

**The run**
- `build/round-2.gate.md` reads `Verdict: PASS`, `Command: ./round-check.sh`, `Scope: round`, `Exit: 0`, `Tree: unchanged`. Its last 80 lines show only plugin validation, so it gives no test count.
- I ran this in the foreground, and it reported 7 passed:

  `uv run --group dev pytest -q -p no:xdist -p no:cacheprovider tests/test_factory_decisions.py::test_the_landing_reads_an_unread_finding_as_no_decision tests/test_factory_decisions.py::test_an_escalation_never_lists_a_finding_as_its_reason tests/test_factory_decisions.py::test_tell_ticks_an_open_finding_and_refuses_any_other_line tests/test_factory_loop.py::test_an_open_finding_stops_nothing tests/test_machine.py::test_a_held_command_keeps_the_agent_session_marker tests/test_retro.py::test_autonomy_counts_read_each_ledger_answer_by_its_mark tests/test_autopilot.py::test_every_signal_has_a_kind`
