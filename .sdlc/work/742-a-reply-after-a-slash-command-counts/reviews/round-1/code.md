VERDICT: PASS

The change meets each Outcome in the intent. I read the diff and the gate record. I did not run any tests myself.

- **Gate:** `build/round-1.gate.md` is green (`./check.sh --round --remote`, exit 0).
- **Gate and stops after a command:** a command that starts no turn leaves `turn_end` set (the keep flag), so the reply after it still counts as a stop or a gate. `test_an_approval_typed_after_a_command_is_the_gate` covers this.
- **Waits:** the wait is split at the command and the parts add up, which `test_a_wait_split_by_a_command_adds_up` checks.
- **Command counts:** a command is now counted even when it is a second in a row or comes before any turn. `test_two_commands_in_a_row_are_both_counted` and `test_a_command_before_any_turn_is_counted` cover these.
- **Command output:** `<local-command-stdout>` and `<local-command-stderr>` entries produce no event, so they add no stop, wait, words or `harness=`. `test_a_commands_output_is_never_the_person` covers this.
- **A command that starts a turn:** the next assistant entry sets `started` and clears the pending command. `test_a_command_that_starts_a_turn_leaves_no_wait` covers this.
- **Reference docs:** `docs/REFERENCE.md` and the module docstring in `scripts/metrics.py` describe the new behaviour.

## Notes
- NIT: scripts/metrics.py:1481: `other` is a boolean but reads like a noun, so `keep` and `other` take a moment to follow. A name such as `bare_command` would be clearer. {style S low}
- Done well: the tests compare a session with a command against the same session without one, through `_counted`. That shows directly that the command changes none of the figures.
