I built the change, and the full check is green on the final tree. Agents' `small` commands now get every slot but the gates' turn (17 of 18) when the base branch runs its round gates remotely first. Every other kind of agent hold stays in the old six-slot room, and a host without remote round gates behaves exactly as before. Nothing is committed.

## Slices built

1. **The rules for which slots a step may take** (R1, R4, R5), in `scripts/run_records.py`:
   - `slot_range()` and `slot_pick()` take `wide`. `slot_pick()` still fills from the top, so `small` commands use the agents' room before going below it.
   - `read_ticket()` reads `wide` as true only for the JSON value `true`.
   - While any `gate` or `accept` ticket waits in the queue, `take_plan()` treats every ticket as narrow.
2. **Admission** (R2, R3, R6):
   - `machine_of()` and `_machine()` add `wide`, read through `factory._round_remote()`, so it comes from the base branch only.
   - `_take_ticket()`, `machine_slots()` and `_use_text()` carry it.
   - `command_hold()` passes `wide` only for a `small` command. No other caller passes it, so whole sessions, `suite` and `remote` commands, remote gates and UI screenshots keep the agents' room.
3. **The core's reading** (R7): `sdlc.py`'s `_machine_at()` adds `wide` from the base branch's `.sdlc/config.toml` via `_config_at()`. A blank value counts as unset, as it does for the factory.
4. **Reporting** (R8, R9):
   - `machine_use()` adds `agents` and `small` (`small` is None unless the wide room is open).
   - `status`'s line now reads, for example, `…(agent 9); agents 6 of 6, small commands 9 of 17; slots by measured fit …`.
   - The board's legend shows the same words in one item, built with `h()`.
5. **Docs and acceptance check** (R10): the factory README (*One machine budget*, *Per-command slots*), MACHINE.md (the model, the legend, the status explanation and its quoted line), REFERENCE.md (the `Machine:` line and the legend), FEATURES.md (the strip's entry), and the docstrings of `machine_pool.py`, `slot_range()` and `_round_remote()`. `checks.md` has `## The docs name the wide room`.

## Tests, and each requirement's broken run

- **R1:** I made `slot_range()` ignore `wide`. `test_the_wide_room_is_every_slot_but_the_turn` failed on `range(12, 18) == range(1, 18)`.
- **R2:** I dropped `and size == "small"` in `command_hold()`. `test_only_a_small_command_takes_the_wide_room` failed with "it took a slot below the agents' room".
- **R3:** I made `_machine()` always pass `wide=True`. All three cases of `test_a_host_without_a_remote_round_gate_keeps_the_agents_room` failed on `True is False`.
- **R4:** I read `wide` as `bool(...)`. `test_a_ticket_is_wide_only_when_it_says_true` failed on the `"yes"` and `1` cases.
- **R5:** I set `open_wide = True` in `take_plan()`. `test_a_waiting_gate_keeps_small_commands_in_the_agents_room` failed on `[5] is None`.
- **R6:** same break as R5. `test_a_check_inside_a_session_starts_once_the_small_commands_end` failed with "it took a slot below the agents' room".
  - On my first version this test stayed green under the break. A normal-level small command ranks behind the waiting check, and the check's own claim already keeps the freed slot. So the test's new small command is now a landing's (`level="land"`), which ranks ahead of the check, and it goes red without the rule.
- **R7:** I dropped `.strip()` in `_machine_at()`. `test_the_hand_gate_reads_the_machine_as_the_factory_does` failed on the case where `round_remote` is blank.
- **R8:** I stopped `status` printing the small-commands figure. The remote-first case of `test_status_names_the_agents_room` failed.
- **R9:** I made `roomWords` read null. `test_the_board_names_the_agents_room` failed on `['agent 6'] == ['agent 6', 'agents 6 of 6']`.
- **R10:** proved by the `checks.md` check, which passes.
- **R11:** the full check (below).

Each piece of code is restored and its test is green again.

## Existing tests updated

These tests pinned the old line or the old budget dict, so they now expect the new figures or the `wide` key:
- `test_status_says_how_each_held_step_was_admitted` and `test_status_says_the_cpu_reading_beside_the_slots` (fixed at 4 slots)
- `test_the_machine_doc_quotes_what_the_code_prints` (10 slots, the hold inside the agents' room)
- `test_the_band_shows_the_slots_in_use_by_kind` and `test_the_strip_says_the_cpu_reading_beside_memory`
- `test_a_ticket_without_a_weight_reads_as_one_gate_slot`
- `test_a_set_gate_jobs_changes_no_budget`, the `machine_of(12)` assertion, and `test_config_defaults_and_its_warnings`. That last one was the only failure in the first full check.

## Runs

- The 14 new and changed tests by name: 34 passed.
- The four test files this change touches most (`test_machine`, `test_gate_queue`, `test_hand_gate`, `test_board`): 1397 passed, 87 skipped. The 7 failures were the cpu-reading status test, since updated.
- `test_feature_map.py`: 15 passed.

Twice my own commands got no slot within five minutes while other builds were running, and the third try ran.

## plan.md and notes.md

I wrote `plan.md` before the code. Since then it also names the extra docs and the existing tests updated above, and says why R6's test uses a landing's command. Nothing is left in `notes.md`.

Every `load_config()` now makes the same base-branch reads `_round_remote()` already does for a `factory.py check`. I left that as it is.

No decisions or findings to raise, and no SKIP REVIEW lines: the change alters admission, so test and behaviour review both stay.

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 598
$ uv run --group dev pytest -q tests/test_machine.py::test_the_wide_room_is_every_slot_but_the_turn tests/test_machine.py::test_a_waiting_gate_keeps_small_commands_in_the_agents_room tests/test_machine.py::test_only_a_small_command_takes_the_wide_room tests/test_machine.py::test_a_host_without_a_remote_round_gate_keeps_the_agents_room tests/test_machine.py::test_a_check_inside_a_session_starts_once_the_small_commands_end tests/test_machine.py::test_the_slot_ranges_keep_room_for_a_check tests/test_machine.py::test_agents_never_fill_the_room_a_check_needs tests/test_gate_queue.py::test_a_ticket_is_wide_only_when_it_says_true tests/test_gate_queue.py::test_status_names_the_agents_room tests/test_gate_queue.py::test_the_board_names_the_agents_room tests/test_gate_queue.py::test_status_says_how_each_held_step_was_admitted tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints tests/test_hand_gate.py::test_the_hand_gate_reads_the_machine_as_the_factory_does tests/test_factory_loop.py::test_config_defaults_and_its_warnings
$ sh -c 'for f in plugins/factory/README.md plugins/factory/MACHINE.md docs/REFERENCE.md; do tr -s "[:space:]" " " < "$f" | grep -qF "wide room" || exit 1; done && tr -s "[:space:]" " " < plugins/factory/README.md | grep -qF "agents 6 of 6, small commands 9 of 17" && tr -s "[:space:]" " " < plugins/factory/MACHINE.md | grep -qF "agents <used> of <size>" && tr -s "[:space:]" " " < docs/REFERENCE.md | grep -qF "agents <n> of <n>" && ! tr -s "[:space:]" " " < plugins/factory/README.md | grep -qF "Agents together never hold more than the pool less"'
$ git grep -n "agents may hold\|slots agents\|legend of the kinds\|names each kind holding slots\|Machine: <used>" -- README.md docs plugins/factory/README.md plugins/factory/MACHINE.md
$ ! git grep -n "Agents together never hold more than the pool less" -- README.md docs plugins
```
