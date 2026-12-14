VERDICT: PASS

## Notes

I found no Critical or High issues in this round's rework. The two items from round 1 that matter for security are both done: the test for the session marker on a held command, and the nit about `tell` printing the words it recorded.

**Trust boundaries in what was reworked**

- **Session marker on a held command (R4): elevation of privilege.** `test_a_held_command_keeps_the_agent_session_marker` (`tests/test_machine.py:1591`) sets `AGENT_SESSION_ENV`, sends a command through `command-run`, and checks that the command saw the marker as `1`. That pins the `**session_marker()` call in `cmd_command_run()`. Without it, an agent's held Bash call could run `tell` and have its words recorded as the person's. The builder says the test failed with the call removed. I ran the test myself and it passes.
- **`tell` prints what it recorded: spoofing.** `cmd_tell` now returns `words` in its output (`factory.py:6931`). The build skill tells the supervisor to show the person those exact words. That closes the low-risk gap I raised in round 1, where a builder could swap `runs/tell.md` between the skill's `Write` and `tell` reading it. A swap would now show up in front of the person. The earlier Low finding is resolved.
- **Findings at landing: tampering and information shown to the approver.** `land_signals()` (`landing.py:1143–1147`) now reports an unread finding under its own `finding` kind and no longer counts it under `open`. `escalation_lines()` (`landing.py:722`) skips findings. Both still fail safe. An unread finding that came from model output still makes the landing ask, and it can't clear a risk signal or count as one of the approver's reasons. The finding's id is a ledger id the script parses, so an agent can't put arbitrary text into the signal line. The worst it can do is add more findings, and that only makes the landing ask more often.
- **No new inputs, commands or dependencies.** The rework adds none. The build skill's `allowed-tools` rule for `tell` is unchanged from round 1.

**Medium**: none.

**Low**
- The `person_chain()` point from round 1 still stands: setting the ledger back to an earlier text the person wrote isn't detected. Its impact is still negligible, and nothing in this rework changes it.

**Checked**
- I read the round-2 builder report and the round-1 security review, then the reworked code: `cmd_tell` and its output, `escalation_lines()`, `land_signals()` and the new `finding` signal kind, the marker test, and the `tell` steps in the build skill.
- I read `decisions.md`. D1 and D2 are open defaults about where a requirement is placed and which file a test lives in. Neither touches security.
- I ran three of the new or changed tests by name, in the foreground: `uv run --group dev pytest -q -p no:xdist tests/test_machine.py::test_a_held_command_keeps_the_agent_session_marker tests/test_factory_decisions.py::test_tell_ticks_an_open_finding_and_refuses_any_other_line tests/test_factory_decisions.py::test_the_landing_reads_an_unread_finding_as_no_decision`. All 3 passed.
- `build/round-2.gate.md` reads `GATE: PASS`. I didn't run the gate myself.
