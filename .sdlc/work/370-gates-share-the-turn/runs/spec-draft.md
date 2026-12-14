---
id: 370
slug: gates-share-the-turn
kind: spec
created: 2026-12-14
updated: 2026-12-14
---

# 370 — Let gates admitted by measured fit share or skip the gate turn · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions checked in the code:
- (a) a factory step chooses fit or fixed weight once, as it enters `machine_slots()` (`cores` set from `measured_cores()` and `_read_cpu()`), and falls back to the fixed weight for good when a reading fails mid-wait (366 R8).
- (b) the cores check (`_cpu_busy()`, `_waiting_cores()`) runs only for a fit step with `held == 0`. A check inside an agent's session skips it.
- (c) the hand gate (`_hand_slot()` in `sdlc.py`) never reads history or the CPU, so it always uses the fixed weight.
- (d) which slots a ticket takes is decided by `slot_pick()` and `take_plan()`, and `factory_records.py` keeps pinned copies of both.

Nits taken in: none

R1. **The ticket says whether the gate needs a turn.** Every ticket gets a `turn` field:
- `_take_ticket()` writes `"turn": false` only for a `gate` whose start the cores check governs: admitted by fit with `held == 0`. Every other ticket gets `"turn": true`.
- `read_ticket()` returns `turn`. It is `False` only when the ticket holds the JSON boolean `false`; when the field is missing, or holds anything else, it is `True`. So an older writer's ticket and the hand gate's still need a turn.
- `factory_records.py`'s copy reads it the same way.
- Check: `tests/test_gate_queue.py::test_the_queue_copies_are_the_factorys` gains cases with `"turn": false`, `"turn": true`, `"turn": "no"` and no `turn`. A new `test_a_ticket_needs_a_turn_unless_it_says_false` asserts the four values. It fails if a missing field or a non-bool reads as `False`.

R2. **A gate with no turn picks like an accept.** `slot_pick()` takes a keyword `turn: bool = True`. A `gate` with `turn=False` picks as an `accept` does today: slots past the turns first, lowest first, then the turns. It still returns as many as it can.
- `take_plan()` passes each ticket's `turn` (`True` when absent).
- `factory.py` and `factory_records.py` change together.
- Check: new `test_machine.py::test_a_gate_with_no_turn_takes_slots_past_the_turns`, run on both modules. With every turn held and enough free slots past them, a `turn=False` gate gets a full plan with no turn slot in it, while a `turn=True` gate gets `None`.
- `test_the_weight_copies_are_the_factorys` is extended to compare `slot_pick` for both `turn` values.

R3. **Two fit gates run at once under `gate_jobs = 1`.** Setup: stand-in history and CPU readings that fit both gates under `usable_cores()`.
- A second `machine_slots(kind="gate")` starts while a first one is held.
- Neither prints `waiting for a gate slot` and neither waits.
- Both holds say `admitted: fit`.
- Check: new `test_machine.py::test_two_gates_admitted_by_fit_run_at_once`. It fails today: the second gate waits on the turn until `SLOT_WAIT`.

R4. **A gate on its fixed weight still takes a turn exactly as today.** This covers a gate with no history, no CPU reading, or a reading that failed.
- A second fixed gate waits on the turn while one is held.
- Check: `test_gate_jobs_gates_fit_and_one_more_waits` and `test_gate_jobs_still_bounds_the_gates_at_once` pass unchanged.
- Check: new `test_machine.py::test_a_gate_on_its_fixed_weight_still_waits_for_a_turn`. With a fit gate held and a second gate that has no history, the second waits for `a gate slot`.

R5. **A fit gate that falls back mid-wait takes a turn again.** When its reading fails mid-wait, the 366 R8 path rewrites its ticket to `"turn": true` along with its `weight`, and from then on it picks with a turn.
- Check: new `test_machine.py::test_a_fit_gate_that_falls_back_needs_a_turn_again`. With the turn held, the CPU stand-in returns a reading, then `None`. The test asserts the ticket's `turn` becomes `true` and the gate waits on the turn. It fails if only `weight` is rewritten.

R6. **A check inside an agent's session keeps its turn.** A `machine_slots(kind="gate", held>0)` admitted by fit writes `"turn": true` and picks with a turn.
- Check: new `test_machine.py::test_a_check_inside_an_agent_keeps_its_turn`.
- `test_the_slot_ranges_keep_room_for_a_check` passes unchanged, and `slot_range()` is not edited.

R7. **Queue order holds.** In `take_plan()`, consider a fit gate behind a ticket ahead that can take what it needs: a fixed gate with its turn free, an accept, or an agent. That ticket claims its slots first, so the fit gate never gets them. When the turn held by a fit gate frees, a fixed gate ahead waiting for it claims it before any ticket behind.
- `queue_order()` is untouched, so a `land` ticket stays first.
- Check: new `test_machine.py::test_a_fit_gate_never_takes_what_a_ticket_ahead_claims`, on both modules.
- Check: `test_gate_queue.py`'s ordering tests pass unchanged.

R8. **Every wait still ends.** No new wait or loop is added. A `turn=False` gate's wait is the same `SLOT_WAIT` clock, past which `SlotWaitExpired` is raised.
- Check: new `test_machine.py::test_a_fit_gate_with_no_room_gives_up_at_the_slot_wait`. With the pool full and a short `SLOT_WAIT`, a fit gate raises `SlotWaitExpired` and holds nothing.

R9. **The hand gate is unchanged.** Its ticket carries no `turn: false`, it reads as needing a turn, and its own `slot_pick("gate", …)` call keeps the default.
- Check: `test_hand_gate.py::test_the_hand_gate_waits_its_turn` and `test_a_hand_gate_with_no_turn_free_never_reads_memory` pass unchanged.
- Check: a new assertion in `test_the_hand_gate_waits_its_turn` that `factory_records.read_ticket()` of its ticket gives `turn: True`.

R10. **The board and `status` still say how each held slot was admitted.** With two fit gates held, `sdlc.py`'s `machine_use()` counts both under `by_admission["fit"]`.
- Check: new `test_machine.py::test_two_fit_gates_show_as_fit_on_the_machine_line`.

R11. **The docs say a fit gate takes no turn.** These sentences are updated:
- the factory README's *One machine budget*: "A gate holds one of the pool's first `gate_jobs` slots, its turn" becomes true of a gate on its fixed weight only, and the turn skip is added to the measured-fit paragraph;
- the README's `gate_jobs` comment in the config block: "the most gates at once" becomes "the most gates on their fixed weight at once";
- `docs/REFERENCE.md`'s measured-fit paragraph;
- `_gate_jobs_warning()`'s "gate_jobs still bounds the gates at once" becomes "... the gates admitted by fixed weight at once";
- the docstrings of `gate_turns()` and `slot_pick()` in both copies.

Check: a `checks.md` section, "A fit gate takes no turn: the docs say so", that greps each of these for the new wording and for the absence of the old.

## Design

**The choice: skip the turn, don't share it.** A gate admitted by fit takes no turn. The cores check already holds back a second gate that wouldn't fit, so for such a gate the turn only serialises. Gates on their fixed weight keep the turn, with `gate_jobs` meaning what it means today.

**Where "no turn" is decided: `machine_slots()`.** The skip applies exactly when the cores check applies: `cores is not None and held == 0`. That is the same condition as the CPU branch at the `# Admitted by fit, its cores must fit too` comment.
- `_take_ticket()` gains a `turn: bool = True` parameter, written into the ticket's JSON. `machine_slots()` passes `turn=not (cores is not None and held == 0)`.
- The local `mine = slot_pick(kind, need, …)` call that decides whether memory is read passes the same `turn`. This keeps 317's rule: a gate that could take none of the free slots doesn't read memory.
- On the R8 fallback (`reading is None` mid-wait), the existing `_note_ticket(where, token, weight=need)` becomes `_note_ticket(where, token, weight=need, turn=True)`, and the local `turn` flips to `True`.

**How a ticket carries it: `read_ticket()`.** It returns `turn`, `True` unless the JSON holds `false`. The same default rule `cause` uses for readers of an older ticket applies. `factory_records.read_ticket()` changes in step and is pinned by `test_gate_queue.py`.

**How slots are picked: `slot_pick(kind, weight, left, slots, gate_jobs, *, turn=True)`.** For `kind == "gate" and not turn`, the gate skips the `first`-turn requirement and takes `rest` exactly as an accept does: slots past the turns first, then the turns. So a fit gate avoids the turn while the pool past it has room, and takes a turn slot only when it must. On a pool where `slots <= gate_jobs` there is nothing past the turns.
- `take_plan()` passes `turn=ticket.get("turn", True)`.
- Agents and accepts ignore `turn`, and `slot_range()` is untouched. Agents still lock only the top `slots - gate_weight + 1`, so a check inside one always finds room.
- `fit_weight()` never exceeds the fixed weight, so a fit gate's need is never more than a fixed gate's.

**Edge cases:**
- **A fixed gate behind a fit gate that holds the turn.** This happens only when the pool past the turns was full. The fixed gate finds no turn free and claims nothing, as a fixed gate behind another fixed gate does today. Steps behind it may start, as an accept or agent may today ("no step waits behind one that couldn't start", 355 R5). When the turn frees, it is ahead in line and claims the turn and every free slot first (R7), and the fit gate's run is bounded by its own timeout, so its wait ends.
- **Two fit gates whose cores don't fit together.** The second waits on `cpu`, as 366 R6 already handles.
- **The landing's tip gate.** It has its own `level: land` history and becomes a fit gate the same way. `queue_order()` puts it first.
- **Mixed versions.** An older `factory.py` (a train run from the base branch while a change carries this one) ignores `turn` and treats a fit gate's ticket as needing a turn. That only changes which ticket that process thinks is owed slots. Each process takes only locks it finds free and holds either a whole plan or nothing, so there is no hold-and-wait and no deadlock. At worst the older process waits a poll longer.

**Reused, not re-derived:** `slot_pick()`'s accept branch, `_note_ticket()`, the hold's `admitted` field (366 R12), `machine_use()`'s `by_admission`, and `SLOT_WAIT`.

## Contracts touched

- **Copies pinned by tests** (AGENTS.md, *The factory*). `factory_records.py` holds copies of `read_ticket()`, `slot_pick()`, `take_plan()` and `gate_turns()`. Each changes in the same diff as `factory.py`'s and stays pinned by `test_gate_queue.py` and `test_machine.py`. No new core file names a record.
- **`factory.py` never imports `sdlc.py`; `sdlc` only reads the factory's files.** The hand gate keeps writing tickets with no `turn`, which read as needing one. Nothing new is written by core.
- **The pool's files are shared across versions** (the `SLOT_NAME` comment). Slot and ticket names are unchanged. The new ticket field is additive, and every reader defaults it to today's behaviour.
- **No new config key.** `[machine] gate_jobs` is deprecated (`DEPRECATED_KEYS`). Its meaning narrows to gates on their fixed weight, which is all the intent asks. `FACTORY_KEYS` and `DEPRECATED_KEYS` are unchanged, so setup's drift is unchanged.
- **Windows** (`tests/test_windows.py`). No new imports or subprocesses, and ticket writes keep going through `_write_atomic()` and `_record_write()`.
- **REVIEW.md, "A doc's claim the change made false".** R11 lists every doc that names the turn, from grepping `turn`, `gate_jobs` and `gates at once`. `AGENTS.md`'s factory paragraph doesn't mention gate turns, so it needs no edit.
- **REVIEW.md, "Two versions of the plugin's code in one run".** Covered under Design, *Mixed versions*.

No invariant in the policy doc needs to change.

## Alternatives rejected

- **Share the turns: more turns while the CPU reading has room.** The turns are fixed slot indices that every reader works out from `gate_jobs` (`gate_turns()`): the hand gate, `status`, the board and older processes. A count that moved with a live reading would have each reader working out different turns. Every reader would need the reading, and the hand gate has none. The cores check would still be needed anyway, so this adds a second moving bound to buy what skipping buys outright.
- **A fit gate never takes a turn slot at all.** On a pool of one slot (or `slots <= gate_jobs`) there is nothing else, so a fit gate could never start. Taking turns last keeps it able to start and leaves the turn free in the usual case.
- **Drop the turn for every gate.** The fixed-weight path has no cores check, so this would let two gates of three quarters of the pool each pile onto a machine with no reading (Windows). That is the overload the turn exists to stop.
- **Let a check inside an agent's session skip the turn too.** The cores check never runs for it (`held > 0`, 366), so its only bound would be the slots. Keeping the turn there costs little: the agent already holds slots, and a fit check's need is often 0 and takes nothing.
- **Mark the ticket `admitted: fit` instead of `turn`.** A check inside an agent's session is admitted by fit but keeps its turn. Naming the field after what `slot_pick()` reads avoids a reader re-deriving the rule.
- **Make a fixed gate waiting on a turn claim the non-turn slots against those behind.** That would hold up accepts and agents behind a gate that can't start, reversing 355 R5.

## Verification

Run unattended:
- `./check.sh` is green: ruff check, `ruff format --check`, pytest across the machine's cores, and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py -n auto` passes. This includes the new tests in R1–R10 and the unchanged R4, R6, R7 and R9 tests.
- `uv run --group dev pytest -q -m portable` passes. The pure `slot_pick` / `take_plan` / `read_ticket` tests are marked `portable`.
- The `checks.md` section for R11 passes through `sdlc.py accept`.

The person's, on a real run:
1. Start two factory builds whose gates have at least 5 measured runs each, on a machine with a CPU reading, with the default `gate_jobs`. Healthy:
   - the second gate starts while the first runs, with no `waiting for a gate slot` line (a `waiting for cores` line is fine);
   - `status`'s `Machine:` line shows both under `by measured fit`.
   
   This is 366's Verification step 2, "Gates sometimes run two at once".
2. While a factory gate admitted by fit runs, start `sdlc.py gate` by hand. Healthy: it takes its turn and the rest of its fixed weight once those slots are free, and never waits past its 30 minutes while slots are free.

