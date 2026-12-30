I built the change, and the full gate passed: `factory.py check 742` ended in `✔ Validation passed`, and a second run said the code had already passed. A reply typed after a slash command that starts no turn is now counted as if the command weren't there. Nothing is committed.

**Slices**
1. **The command's output is never the person.** `read_events()` skips a user entry whose text opens with `<local-command-stdout>` or `<local-command-stderr>`, through a new `COMMAND_OUTPUT_RE`. Such an entry makes no event: no stop, no wait, no words, and nothing added to `harness=`.
2. **A command no longer clears the wait.** When a turn has ended, a slash command that isn't a plugin's skill records the wait up to the command, then moves `turn_end` to the command's time instead of clearing it. The reply after it is then read as it is today.
   - `read_events()` marks the command `started: True` when the same session's next entry is the agent's output. Such a command clears `turn_end` as before, so an interrupt during a custom command's turn is still no stop.
   - The flag is set per session. An interleaved session's output can't clear another session's wait.
3. **Every such command is counted.** It goes into `command=` whether or not a turn has ended: in the stage the open wait belongs to, else the current one. That covers a second command in a row and one typed before any turn. A plugin's skill, a reply and an interrupt clear `turn_end` as they did.

**Tests added** (`tests/test_metrics.py`; each compares a session with the command against the same session without it):
- `test_an_approval_typed_after_a_command_is_the_gate`: same stops, gate, kinds and waits.
- `test_a_wait_split_by_a_command_adds_up`: a 60-minute wait becomes a 2-minute response plus 58 minutes away, and the two add up to the 60.
- `test_two_commands_in_a_row_are_both_counted`: `command=2`, and the reply after them still counts.
- `test_a_commands_output_is_never_the_person`: no event, same words, same `harness=`.
- `test_a_command_before_any_turn_is_counted`: counted in design, and in intent before any skill.
- `test_a_command_that_starts_a_turn_leaves_no_wait`: the interrupt during a custom command's turn is no stop. It passed before the change too, because it guards today's behaviour.
- `test_another_slash_command_is_not_a_stop` is unchanged.

**Broken runs**
- **Output skip:** disabling the `continue` made `test_a_commands_output_is_never_the_person` fail (a `human` event at 4:30) and `test_an_approval_typed_after_a_command_is_the_gate` fail (response 30 s against 60 s).
- **Moving `turn_end`:** setting `turn_end = None` again made the approval test fail (0 stops against 1), the wait test fail (away 0 against 58 min) and the two-commands test fail (2 stops against 3).
- **The `started` guard:** dropping `not event.get("started")` made `test_a_command_that_starts_a_turn_leaves_no_wait` fail (3 stops against 2).
- **Counting with no open wait:** gating the count on `turn_end is not None` made `test_a_command_before_any_turn_is_counted` fail ((0, 0) against (1, 1)).

Each change was put back with Edit, and the whole file then passed: 308 tests.

**Docs.** I extended the event list in the `metrics.py` docstring with `started?` on `human` (extended, not redefined), added a sentence on commands to the same docstring, and added one to `docs/REFERENCE.md`'s stops paragraph. No trailer gained, lost or changed a field. There is no `plan.md` and nothing left in `notes.md`.

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q tests/test_metrics.py -k "…new tests…"` before the code: 5 failed, 1 passed (the started-turn guard).
- After the code: `uv run --group dev pytest -q tests/test_metrics.py`: 308 passed.
- Each broken run above was done by name, red on its assertion, and the file was green again after the restore.
- `uv run --group dev ruff check scripts/metrics.py tests/test_metrics.py`: all checks passed. `ruff format --check`: 2 files already formatted.
- `factory.py check 742`: the full gate ran and ended `✔ Validation passed`. A rerun said the code had already passed (2026-12-30T16:08:45Z) and nothing ran.
- `git grep -n "harness=\|command="` over `README.md` and `docs/` (outside REFERENCE.md): no other place restates the stops rule.
