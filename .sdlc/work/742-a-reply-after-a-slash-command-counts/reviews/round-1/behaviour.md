VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The spec names no command a person would run. The closest end-to-end path is `read_events()` into `summarize()` on made-up transcripts. The new tests in `tests/test_metrics.py` run exactly that, with and without the command, so I ran them.
- Docs: the `scripts/metrics.py` docstring and `docs/REFERENCE.md` are updated. I read the docstring diff and not the REFERENCE.md edit.
- Not run: the full suite, which the gate record covers. `build/round-1.gate.md` shows `GATE: PASS` (`./check.sh --round --remote`, exit 0).

## Evidence
- **Tests:** I ran `pytest -n 1 tests/test_metrics.py -k "command or approval or wait_split or output"`. All 65 passed.
- **Outcome against the new tests:** each Outcome bullet has a test that compares a session with the command against the same one without it.
  - **Approval after a command:** `test_an_approval_typed_after_a_command_is_the_gate` shows the `yes` after `/reload-plugins` and its output gives the same stops, gate, extras, kinds, response and away as the `yes` alone.
  - **Split wait:** `test_a_wait_split_by_a_command_adds_up` shows a 60-minute reply with a command two minutes in gives 2 minutes of response and 58 away. The parts sum to the same total as with no command.
  - **Command output:** `test_a_commands_output_is_never_the_person` shows `<local-command-stdout>` and `<local-command-stderr>` make no event. They add no stop, no words and no `harness=`.
  - **Counts in `command=`:** `test_two_commands_in_a_row_are_both_counted` and `test_a_command_before_any_turn_is_counted` cover a second command in a row and one before any turn.
  - **Command that starts a turn:** `test_a_command_that_starts_a_turn_leaves_no_wait` shows an interrupt after a custom command's agent output is no stop.
  - **Untouched tests:** `test_another_slash_command_is_not_a_stop` still passes, as does the 410 R9 message-first test.
- **Code diff:** `read_events()` skips entries that match `COMMAND_OUTPUT_RE`. It marks a command `started` when agent output follows it. In `summarize()`, a command that isn't a plugin's skill is counted in `command` whether or not a turn has ended. When a turn has ended and no agent output followed the command, `turn_end` moves to the command's time instead of clearing. Plugin skills, replies and interrupts still clear it.
- **No new trailer fields:** the `started?` key is only an internal event field, and the docstring says so.
