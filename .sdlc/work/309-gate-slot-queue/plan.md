---
id: 309
slug: gate-slot-queue
kind: plan
created: 2026-12-07
updated: 2026-12-07
---

# 309 — Gate slots go to a queue: landings first, then changes others wait on, then who waited longest · plan

> Written by the builder after reading `gate_slot()`, `cmd_gate()`, `cmd_check()`, `cmd_hold()`,
> `_change_trees()` and `held()` in `factory.py`; `_hand_slot()`, `cmd_gate()`, `print_status()` and
> `cli_status()` in `sdlc.py`; `factory_records.py`'s autopilot section; `board.py`'s `state()` and
> `_lock_held()`; `board.html`'s `render()`; and the slot tests in `tests/test_factory_gate.py` and
> `tests/test_hand_gate.py`.

## Files to change

- `plugins/factory/scripts/factory.py`: the queue's names (`TICKET_NAME`, `TICKET_LOCK`,
  `TICKET_GLOB`, `URGENT_FILE`, `URGENT_AFTER`, `QUEUE_LEVELS`), `read_ticket()`, `read_urgent()`,
  `queue_order()` (pure); `gate_dependents()`, built on `_change_trees()`, `held()`, `work_rel()` and
  `names_change()`; `_take_ticket()`, `_drop_ticket()`, `_live_tickets()` and `gate_queue_at()`;
  `gate_slot()` gains `level`, the ticket, the place rule and the place line, keeping its
  `_try_lock()`/`_unlock()`, `SLOT_WAIT` clock, memory wait and both exceptions; `cmd_gate()` and
  `cmd_check()` pass their level; `cmd_urgent()` and its `@command`, after `hold` in `HELP_ORDER`.
- `plugins/factory/scripts/factory.py`'s `_unlock()` (found while building): on POSIX it did
  nothing, leaving a flock to the descriptor's close, so a waiter that probed a slot and "let it
  go" kept holding it, and the queue deadlocked. It now unlocks with `LOCK_UN`; every other caller
  closes the descriptor right after, so nothing else changes. The hand gate uses `_slot_unlock()`,
  a copy in `sdlc.py`, and `closing.py`'s `_unlock()` is left alone.
- `SLOT_GRACE` and `SLOT_GRACE_POLL` in both scripts (round 1, found by the suite): a gate that
  finds too few slots free tries again every 10ms for 0.25s before it counts as waiting. A gate
  ahead that has just taken its slot still holds its ticket for a moment, and without the grace a
  gate with a slot to spare said it waited behind it, which R12 forbids.
- `gate_dependents()` reads each worktree's `intent.md` itself and skips one that won't read (round
  1, C1). It no longer goes through `_change_trees()`, so `dep_states()` keeps its own behaviour.
- `scripts/factory_records.py`: core's copies, beside the autopilot section: the ticket and urgent
  names, `URGENT_AFTER`, `QUEUE_LEVELS`, `read_ticket()`, `read_urgent()`, `queue_order()`.
- `scripts/sdlc.py`: `gate_queue()`, the read-only queue (`O_RDONLY`, removes nothing) for `status`
  and the board; `_hand_dependents()`; `_hand_slot()` takes a ticket at `normal`, waits its place,
  clears dead tickets and says its place; `print_status()`'s `Gate queue` section, filled in
  `cli_status()` (text only; `--json` unchanged); the comment above `SLOT_NAME`.
- `scripts/board.py`: `state()` carries `gate_queue` (`sdlc.gate_queue()`); `scripts/board.html`
  draws it as a strip, every node by `h()`/`textContent`, shown only when the list isn't empty.
- `tests/test_gate_queue.py` (new): R1–R13, R14's copies, R15, R17's portable marks.
- `tests/test_hand_gate.py`: `test_the_hand_gate_waits_its_turn` (R14).
- `tests/test_board.py`: `test_the_board_shows_the_gate_queue` (R16).
- Docs: `AGENTS.md` (the factory paragraph: core reads the ticket and urgent files and the hand
  gate writes a ticket; autopilot never marks a change urgent), `plugins/factory/README.md` (the
  slot wait, the `urgent` command), `docs/REFERENCE.md` (the hand gate's slot wait), and whichever
  feature map `tests/test_feature_map.py` asks to name the new command.

## Work order

1. **The order, pure.** `queue_order()`, `read_ticket()`, `read_urgent()` and the names in
   `factory.py`, and their copies in `factory_records.py`. Tests: R2, R3, and the copies half of R14.
2. **Tickets and the factory's wait.** `_take_ticket()`/`_drop_ticket()`/`_live_tickets()`,
   `gate_dependents()`, then `gate_slot(level=)` and the callers' levels. Tests: R1, R4, R5, R6, R9
   (the waiter's half), R10, R11, R12, R13. The existing slot tests are the regression check.
3. **`urgent`.** `cmd_urgent()`, which writes the common dir by temp file and `os.replace()`.
   Tests: R7, R8.
4. **The hand gate in the queue.** `_hand_slot()` with the copies through `factory_records`.
   Test: R14's `test_the_hand_gate_waits_its_turn`; the existing hand gate tests unchanged.
5. **Status and board.** `sdlc.gate_queue()`, `status`'s section, the board's `gate_queue` and its
   strip. Tests: R15, R16, R9's `status` half.
6. **Docs.** Then `./check.sh` through `factory.py check 309`.

## Tests

All in `tests/test_gate_queue.py` but where named.

- R1 `test_a_waiting_gate_leaves_a_ticket_and_takes_it_away`: a ticket while a waiter waits, none
  after a take, a `SlotWaitExpired`, a `MemoryWaitExpired`, and an exception in the block's entry.
- R2 `test_the_queue_orders_by_level_then_dependents_then_wait` (portable): a table of tickets.
- R3 `test_a_long_wait_counts_as_urgent`, `test_urgent_after_is_inside_the_slot_wait` (portable).
- R4 `test_a_freed_slot_goes_to_the_landing_first`,
  `test_a_freed_slot_goes_to_the_change_others_wait_on`: child processes hold and wait.
- R5 `test_each_gate_asks_its_level`: `gate_slot` stubbed to record its level.
- R6 `test_dependents_count_open_changes_that_wait`: real worktrees.
- R7 `test_urgent_is_set_in_the_common_dir_alone` (portable).
- R8 `test_urgent_is_the_persons_alone` (portable).
- R9 `test_a_dead_ticket_is_ignored_and_cleared` (portable).
- R10 `test_nothing_preempts_a_running_gate`.
- R11 `test_memory_pressure_holds_the_head_of_the_queue`.
- R12 `test_an_uncontested_gate_starts_as_before`; existing gate and hand-gate tests unchanged.
- R13 `test_a_waiting_gate_says_its_place`.
- R14 `test_the_hand_gate_waits_its_turn` (`tests/test_hand_gate.py`),
  `test_the_queue_copies_are_the_factorys` (portable); `test_every_shared_name_is_the_factorys`
  pins the names too.
- R15 `test_status_shows_the_gate_queue`.
- R16 `test_the_board_shows_the_gate_queue` (`tests/test_board.py`).
- R17 the portable marks above, and `tests/test_windows.py`'s scans over the new code.

## Rollback

`git revert` undoes the code. It does not remove files written to the git common dir:
`sdlc-factory-gate-ticket-*.json`/`.lock` (removed by their own gate; a crashed one's are cleared by
the next waiter, and harmless to an older script, which never reads them) and
`sdlc-factory-gate-urgent.json` (read by nothing after a revert). To clear them by hand:
`rm "$(git rev-parse --git-common-dir)"/sdlc-factory-gate-ticket-* "$(git rev-parse
--git-common-dir)"/sdlc-factory-gate-urgent.json`.
