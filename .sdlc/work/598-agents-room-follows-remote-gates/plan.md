---
id: 598
slug: agents-room-follows-remote-gates
kind: plan
created: 2026-12-26
updated: 2026-12-26
---

# 598 — The agents' room follows how gates run, and status shows it · plan

> Written after reading `run_records.py`'s pool rules, `machine_pool.py`'s admission,
> `factory.py`'s `command_hold()`, `cmd_command_run()` and `_round_remote()`, `sdlc.py`'s
> `_machine_at()`, `machine_use()` and `status`'s machine line, `board.html`'s `machineLine`, and
> the tests that pin them.

## Files to change

- `scripts/run_records.py`: `slot_range(kind, slots, wide=False)`, `slot_pick(..., wide=False)`
  passing it through, `take_plan()` reading each ticket's `wide` and treating every ticket as
  narrow while a `gate` or `accept` ticket is in the queue, `read_ticket()` keeping `wide` as it
  keeps `turn` (True only for the JSON `true`). Docstrings of each, and the queue's comment.
- `plugins/factory/scripts/machine_pool.py`: `machine_of(slots, wide=False)` adds `"wide"`;
  `_machine(root)` sets it from `factory._round_remote(root)`; `_take_ticket(..., wide)` writes
  it; `machine_slots(..., wide=False)` passes it to the ticket, the memory-deciding `slot_pick()`
  and `_use_text(kind, free, slots, wide)`. The module docstring's *Weights* names the wide room.
- `plugins/factory/scripts/factory.py`: `command_hold()` passes
  `wide=machine.get("wide", False) and size == "small"` (a test's hand-built machine dict has no
  `wide`). `_round_remote()`'s docstring names its second reader, and (patch 1) it reads the base
  branch's `.sdlc/config.toml` through `_base_file()`, `_base_factory()`'s cache factored out, so
  every `load_config()` doesn't add a `git show`; `tests/test_train.py`'s `TRAIN_GIT_BOUND` is the
  measured 533.
- `scripts/sdlc.py`: `_machine_at()` adds `wide`, read from the base branch's `.sdlc/config.toml`
  through `_config_at()` (`round_check` and `round_remote` both non-blank strings);
  `machine_use()` adds `agents` and `small` (`{used, size}`, `small` None unless wide), counted
  from each live agent hold's `slots`; `status`'s machine line inserts `agents <n> of <n>[, small
  commands <n> of <n>]; ` after the kinds.
- `scripts/board.html`: `machineLine` adds one legend item, class `room`, worded as `status`
  words it, built with `h()`, only when the reading carries `agents`.
- Tests:
  - `tests/test_machine.py`: R1's `test_the_wide_room_is_every_slot_but_the_turn`, R5's
    `test_a_waiting_gate_keeps_small_commands_in_the_agents_room`, R2's
    `test_only_a_small_command_takes_the_wide_room`, R3's
    `test_a_host_without_a_remote_round_gate_keeps_the_agents_room`, R6's
    `test_a_check_inside_a_session_starts_once_the_small_commands_end`; the machine-dict equality
    in `test_a_set_gate_jobs_changes_no_budget` and `machine_of(12)`'s gains `wide: False`.
  - `tests/test_gate_queue.py`: R4's cases on `read_ticket()`, R8's
    `test_status_names_the_agents_room` and the updated
    `test_status_says_how_each_held_step_was_admitted`, R9's
    `test_the_board_names_the_agents_room`, and `test_the_machine_doc_quotes_what_the_code_prints`
    on a pool of 10 with its hold inside the agents' room.
  - `tests/test_hand_gate.py`: `test_the_hand_gate_reads_the_machine_as_the_factory_does`
    extended to `wide` (R7).
- Docs: `plugins/factory/README.md` (*One machine budget*, *Per-command slots*),
  `plugins/factory/MACHINE.md` (the model, the strip's legend, the `status` explanation and its
  quoted line), `docs/REFERENCE.md`'s `Machine:` line and its board legend; the module docstring
  of `machine_pool.py` and `_round_remote()`'s.
- `tests/test_board.py`: `test_the_band_shows_the_slots_in_use_by_kind` and
  `test_the_strip_says_the_cpu_reading_beside_memory` read the new figures and legend item;
  `tests/test_gate_queue.py`'s `test_status_says_the_cpu_reading_beside_the_slots` the new line.
- `.sdlc/work/598-agents-room-follows-remote-gates/checks.md` (new): `## The docs name the wide
  room` (R10).

Reused, not re-derived: `factory._round_remote()` (the base branch's two keys),
`sdlc._config_at()` (the base branch's config over the defaults), `step_weight()`,
`gate_turns()`, `command_kind()`'s `size` that `cmd_command_run()` already works out.

## Work order

1. **The pure rules** (R1, R4, R5): `slot_range`, `slot_pick`, `read_ticket`, `take_plan` in
   `run_records.py`, with their portable tests. Nothing calls `wide` yet, so the pool behaves as
   before.
2. **Admission** (R2, R3, R6): `machine_of`/`_machine`, the ticket, `machine_slots`,
   `command_hold`. Tests through `_machine()` on a committed base-branch config, so a checkout's
   own keys are shown to widen nothing.
3. **The core's reading** (R7): `_machine_at()`'s `wide`, pinned to `_machine()` in the hand-gate
   test.
4. **Reporting** (R8, R9): `machine_use()`'s figures, `status`'s line, the board's legend item.
5. **Docs and the acceptance check** (R10), then the full `check` (R11).

## Tests

- R1: `test_the_wide_room_is_every_slot_but_the_turn` (portable, pure), over 1, 2, 4, 10, 18,
  64; `test_the_slot_ranges_keep_room_for_a_check` unchanged.
- R2: `test_only_a_small_command_takes_the_wide_room`: remote-first base, 18 slots, six agent
  holds; eleven `small` `command_hold()`s start with no wait, a `suite` gives up.
- R3: `test_a_host_without_a_remote_round_gate_keeps_the_agents_room`: no keys, only
  `round_remote`, and the keys in the checkout alone; a `small` command gives up.
- R4: `test_a_ticket_is_wide_only_when_it_says_true`, parametrized over absent, `true`, `false`,
  `"yes"`, `1`.
- R5: `test_a_waiting_gate_keeps_small_commands_in_the_agents_room` (portable, pure).
- R6: `test_a_check_inside_a_session_starts_once_the_small_commands_end`, a threaded check;
  the new small command it tries while the check waits is a landing's (`level="land"`), which
  ranks ahead of the check: a `normal` one behind it is kept out by the check's own claim in
  `take_plan()`, so only a ticket ahead shows R5's rule at work.
  `test_agents_never_fill_the_room_a_check_needs` unchanged.
- R7: `test_the_hand_gate_reads_the_machine_as_the_factory_does` extended with config.toml cases.
- R8: `test_status_names_the_agents_room`, and the updated admission line.
- R9: `test_the_board_names_the_agents_room`, under node.
- R10: `checks.md`'s `## The docs name the wide room`; MACHINE.md's line by
  `test_the_machine_doc_quotes_what_the_code_prints`.
- R11: `factory.py check 598`.

## Rollback

`git revert` undoes it all. A ticket written with `wide: true` by this code lives only while its
step waits, in the git common dir; an older reader ignores the field, so nothing is left to undo.
No config key, record or trailer is written.
