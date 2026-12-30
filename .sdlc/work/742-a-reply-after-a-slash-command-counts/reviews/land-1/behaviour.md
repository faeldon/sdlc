VERDICT: PASS

## Notes
- There is no `checks.md` for this change, so I had no acceptance checks to read.
- The gate record `build/round-1.gate.md` shows `GATE: PASS` (`./check.sh --round --remote`, exit 0). I didn't run the whole suite myself.
- The spec names no command a person would run. The closest end-to-end path is `read_events()` into `summarize()` on made-up transcripts. The new tests in `tests/test_metrics.py` run exactly that, so I ran them.
- I found nothing for a CHANGE or a DECISION.

## Evidence
- I ran `pytest tests/test_metrics.py -n 2` on the rebased tree. All 308 tests passed.
- I read the diff against `75dc1e74`: `scripts/metrics.py`, the `docs/REFERENCE.md` paragraph on stops, and the new tests. Each Outcome bullet has a test that compares a session with the command against the same one without it:
  - **Approval after a command:** `test_an_approval_typed_after_a_command_is_the_gate`.
  - **Split wait:** `test_a_wait_split_by_a_command_adds_up`.
  - **Two commands in a row:** `test_two_commands_in_a_row_are_both_counted`.
  - **Command output:** `test_a_commands_output_is_never_the_person`.
  - **Command before any turn:** `test_a_command_before_any_turn_is_counted`.
  - **Command that starts a turn:** `test_a_command_that_starts_a_turn_leaves_no_wait`.
- `COMMAND_OUTPUT_RE` skips `<local-command-stdout>` and `<local-command-stderr>` entries in `read_events()`, so they make no event and `harness=` keeps its meaning.
- A command gets `started` set when agent output follows it. Without that, `summarize()` moves `turn_end` to the command's time instead of clearing it. A plugin skill, a reply and an interrupt still clear it.
- `started` is only an internal event key. No trailer field changes, `metrics.py` stays pure, and the docstring and REFERENCE.md were updated to match.
