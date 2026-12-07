---
id: 309
slug: gate-slot-queue
kind: spec
created: 2026-12-07
updated: 2026-12-07
---

# 309 — Gate slots go to a queue: landings first, then changes others wait on, then who waited longest · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions checked in the code:
- Every factory gate and every agent's `check` takes a slot through `gate_slot()` (`plugins/factory/scripts/factory.py`), called from `cmd_gate()` and `cmd_check()`.
- The hand gate takes the same slots through its own copy, `_hand_slot()` in `scripts/sdlc.py`, and `tests/test_hand_gate.py` pins that copy.
- A slot is an flock or `msvcrt` lock on `sdlc-factory-gate-<k>.lock` in the git common dir.
- `hold` writes both the held change's `depends_on:` and its `runs/held.md` (`cmd_hold()`).
- A landing's gate is always `gate --land`, with `--build` at a train's tip. Bisected prefixes and a landing of one change also use `--land`.

New tests go in `tests/test_gate_queue.py` unless another file is named.

R1. While a gate waits, it leaves a ticket in the git common dir. The ticket is `sdlc-factory-gate-ticket-<token>.json`, holding its `change`, `level` (`land` or `normal`), `dependents`, `pid` and `since` (wall-clock seconds), with a lock on its own `sdlc-factory-gate-ticket-<token>.lock` beside it. The ticket and its lock file are removed when the gate takes a slot, and on every other way out: `SlotWaitExpired`, `MemoryWaitExpired`, or an exception. `test_a_waiting_gate_leaves_a_ticket_and_takes_it_away` fails if a ticket stays after any of the three.

R2. One pure function, `queue_order(tickets, urgent, now)`, orders the queue:
- First by level: `land`, then `urgent`, then `normal`.
- Within a level, the ticket with more `dependents` goes first.
- Then the earlier `since`.
- Then the token, so two readers always agree.

A change named in the urgent file ranks `urgent` unless its ticket is already `land`. `test_the_queue_orders_by_level_then_dependents_then_wait` checks this on a table of tickets and fails on any other order.

R3. A `normal` ticket whose `since` is `URGENT_AFTER` seconds or more before `now` ranks as `urgent`: above a fresh `normal`, still below `land`. `test_a_long_wait_counts_as_urgent` checks this. `test_urgent_after_is_inside_the_slot_wait` fails unless `0 < URGENT_AFTER < SLOT_WAIT`.

R4. A freed slot goes to the best live ticket. A waiter takes a slot only when its place, counted from 0, is less than the number of slots it finds free. Two tests use child processes holding the only slot:
- `test_a_freed_slot_goes_to_the_landing_first`: a `normal` waiter that started first and a `land` waiter that started later. When the slot frees, the `land` waiter gets it.
- `test_a_freed_slot_goes_to_the_change_others_wait_on`: two `normal` waiters, and the later one has more dependents. The later one gets the slot.

R5. Each gate asks for its level:
- `cmd_gate(land=True)`, with or without `build`, asks for `land`.
- `cmd_gate()` in a build round and `cmd_check()` ask for `normal`.

`test_each_gate_asks_its_level` checks this with `gate_slot` stubbed to record the level it was given.

R6. A ticket's `dependents` is counted when the ticket is written, by `gate_dependents(root, change)`. It is the number of open changes (a worktree's own, not `stage: dropped`, not the change itself) whose `depends_on:` or `runs/held.md` names the change. Matching uses `names_change()`, never a prefix. `test_dependents_count_open_changes_that_wait` fails if any of these is counted: a dropped change, the change itself, a change whose number only shares a prefix, or the same waiter twice (once by `depends_on:` and again by `held.md`).

R7. `factory.py urgent <id>` marks the change urgent in `sdlc-factory-gate-urgent.json` in the git common dir, and `urgent <id> --clear` removes the mark. A ticket already waiting reads the file on its next poll. `test_urgent_is_set_in_the_common_dir_alone` fails in any of these cases:
- the main checkout or the change's worktree shows a `git status` entry afterwards;
- a ticket waiting before the mark keeps its `normal` rank;
- `--clear` leaves the change marked.

R8. `urgent` is the person's alone. It is refused, writing nothing, in these cases:
- under a live autopilot run (`autopilot_running()`);
- for an id that names no change (`find_change()`).

`test_urgent_is_the_persons_alone` checks both refusals and that the file is unchanged.

R9. A dead ticket is one whose `.lock` no process holds. Every reader ignores it when ranking. A waiting gate also removes it, json first and then the lock file. `status` and the board ignore it and remove nothing. `test_a_dead_ticket_is_ignored_and_cleared` fails if a dead ticket ahead keeps a slot idle, or if `status` deletes it.

R10. Nothing pre-empts a gate already running. A `land` waiter that arrives while a `normal` gate holds the only slot waits until that gate releases it. The holder gets no signal, and its record is written as today. `test_nothing_preempts_a_running_gate` checks this.

R11. Memory pressure still holds every gate. With `memory_pressure()` stubbed to `True`, the best ticket that finds a slot free lets it go. No ticket behind it takes the slot. Past `SLOT_WAIT` it raises `MemoryWaitExpired`, as today. `test_memory_pressure_holds_the_head_of_the_queue` checks this. The existing memory tests in `tests/test_factory_park.py` and `tests/test_hand_gate.py` pass unchanged.

R12. An uncontested gate starts as it does today. This covers two cases: no other live ticket and a free slot, or `gate_jobs` above 1 with a slot to spare for every ticket ahead. Either way the gate takes a slot with `waited == 0.0`, and stderr shows no waiting line and no place line. `test_an_uncontested_gate_starts_as_before` checks this. Every existing test in `tests/test_factory_gate.py`, `tests/test_factory_park.py` and `tests/test_hand_gate.py` passes unchanged, the exact `waiting for a gate slot (…)` lines included.

R13. A waiting gate says its place and why. On stderr it prints `<change>: place <n> in line for a gate slot (<level>; <k> open changes wait on it; waited <s>s)`. It prints the line once when it starts waiting, and again only when its place or its effective level changes. This line comes after the existing `waiting for a gate slot` line, which is unchanged. `test_a_waiting_gate_says_its_place` fails on a line repeated with nothing changed, or on a line missing after a change.

R14. The hand gate shares the queue:
- `_hand_slot()` writes the same ticket at `normal` with its change's dependents, which `sdlc.py` counts from its own `depends_on()` over the open changes and their `runs/held.md`.
- It honours the order and the urgent file.
- It removes its ticket on every way out.

`test_the_hand_gate_waits_its_turn` (in `tests/test_hand_gate.py`) fails if the hand gate takes a freed slot ahead of a `land` waiter. `test_the_queue_copies_are_the_factorys` fails if `factory_records.py`'s copies differ from `factory.py`'s: the ticket and urgent file names, `URGENT_AFTER`, the ticket parser, and `queue_order()` checked on the R2 table.

R15. `sdlc.py status` shows the queue. When any live ticket exists, a `Gate queue` section lists each one in `queue_order()`, with its change, its effective level, its dependents and how long it has waited. With none, no section is shown. `status` reads tickets and tries their locks read-only, never creating or removing a file. `test_status_shows_the_gate_queue` checks this.

R16. The board shows the queue. `/state.json` carries `gate_queue`, the same list in the same order (`[]` for none), and the page builds it with `textContent` alone. The board never creates or removes a ticket, and opens each lock `O_RDONLY`, as `_lock_held()` does. `test_the_board_shows_the_gate_queue` (in the board's tests) checks this.

R17. The queue runs on Windows:
- A ticket's content and its liveness lock are separate files, so a reader never meets a mandatory byte lock.
- Every write passes `newline="\n"` and lands by `os.replace()` from a temp file in the same directory.
- `fcntl`/`msvcrt` are imported only inside `_try_lock()`/`_unlock()`, as today.

The tests for R2, R3, R7, R8, R9 and R14's copies are marked `portable`. `tests/test_windows.py`'s existing scans pass over the new code.

## Design

**Files in the git common dir.** All of them sit beside the slot locks, are never in a tree and are never shown by `git status`:
- `sdlc-factory-gate-ticket-<token>.json` and `sdlc-factory-gate-ticket-<token>.lock`, one pair for each waiting gate. `<token>` is `<pid>-<8 hex>`. The waiter opens and locks the `.lock` first, then writes the `.json` by temp file and `os.replace()`. So a `.json` whose lock is free belongs to a process that is gone, or that just finished and is removing it. Either way it is not in line. The lock is held on an open descriptor, so the OS frees it however the gate ends, as the slots already work. `pid` is kept only to show.
- `sdlc-factory-gate-urgent.json`: `{"changes": {"<NNN-slug>": "<UTC stamp>"}}`, written only by `factory.py urgent`.

**`gate_slot(root, jobs, change, level="normal")`.** Same signature plus `level`, same yield, same `SLOT_WAIT` clock and the same two exceptions. Inside:
1. Compute `dependents` with `gate_dependents()`, once. It reads `_change_trees()` (each worktree's `intent.md`: `stage`, `depends_on`) and each of those changes' `runs/held.md` (`held()`). It runs once and not on every poll, because it walks every worktree.
2. Write the ticket.
3. On each poll, every `SLOT_POLL`:
   - Read every ticket `.json` and try each `.lock`. Unlink the dead pairs (R9). Read the urgent file; a missing or unreadable file counts as empty, never an error.
   - Rank with `queue_order()` and find its own place `p`.
   - Try the slots in order, holding each one it gets, until it holds `p + 1`.
   - If it got `p + 1`, keep one and release the rest. Otherwise release all of them.
4. Once it holds a slot, read memory exactly as today. Under pressure it releases the slot and waits `MEMORY_POLL`, keeping its place in line.
5. In `finally`, remove the ticket (json, then the lock file), then close the slot descriptors as today.

Two waiters probing slots at the same moment can each count too few free slots. That costs a retry of `SLOT_POLL`. It never puts anyone ahead of their place. The existing `waiting for a gate slot (…)` line is kept exactly as it is (R12, R13), and the place line is added after it.

**Callers.** `cmd_gate()` passes `"land" if land else "normal"`, and `cmd_check()` passes `"normal"`. `Waited:` in a gate record, `SLOT_BUSY`, `MEMORY_BUSY` and parking are unchanged, so no record format changes and `factory_records.py`'s record copies stay as they are.

**`factory.py urgent <id> [--clear]`.** A new `@command` after `hold` in `HELP_ORDER`.
- It refuses first under `autopilot_running()`, then for an id `find_change()` doesn't find (R8).
- It writes the file by temp file and `os.replace()`, and prints the change with `urgent: true|false`. A mark lasts until it is cleared.
- Ranking only touches live tickets, so a mark left on a change that has since closed does nothing. `--clear` on an unmarked change is a no-op that exits 0.

It is not a `STEPS` entry: it is not a step of a run. No skill runs it. The person runs it from a terminal, and the factory README says how.

**`queue_order()` and its copy.** It is pure: tickets in, plus the urgent set and `now`, and the ordered list out, each item carrying its effective level. `factory.py` owns it. `scripts/factory_records.py` keeps core's copy beside `AUTOPILOT_STATE`: the ticket and urgent names, `URGENT_AFTER`, `read_ticket()` and `queue_order()`. `_hand_slot()`, `status` and the board all read through it. Reading the lock files stays in `sdlc.py` and `board.py`, which already have `_try_lock()` and `_lock_held()`, so `factory_records.py` stays free of subprocesses.

**`URGENT_AFTER`.** Proposed as `GATE_TIMEOUT` (30 minutes), which is a wait behind one full gate and half of `SLOT_WAIT`. It is a constant, not a config key (see Alternatives).

**Hand gate.** `_hand_slot()` gets the same queue logic, at level `normal`. It counts dependents with `sdlc.py`'s `depends_on()` over `change_dirs()`' open, non-dropped changes, plus each one's `runs/held.md`. Its own wait limit (`SLOT_WAIT = GATE_TIMEOUT` in `sdlc.py`) is unchanged. Because that limit equals the proposed `URGENT_AFTER`, a hand gate refuses before it would ever age into `urgent`. The person can mark its change urgent instead.

**Status and board.**
- `status` prints `Gate queue` (R15) in its text output only. `status --json`, which autopilot reads, is unchanged.
- The board adds `gate_queue` to `/state.json`, and a strip that shows only when the list is non-empty, each row built with `textContent` (R16).

**Docs this makes false, edited in the same change:**
- `AGENTS.md`, the factory paragraph: core now reads the ticket and urgent files and the hand gate writes a ticket. The autopilot list also gains "never marks a change urgent".
- `plugins/factory/README.md`: the gate's slot wait, and the new `urgent` command.
- `docs/REFERENCE.md`: around the hand gate's slot wait.
- `scripts/sdlc.py`'s comment above `SLOT_NAME`, which lists the copies.

## Contracts touched

**This needs a policy edit, so it is the person's decision.** `AGENTS.md` names the records-ledger line as "the one file core writes for the factory to read". Under this design the hand gate also writes a gate ticket, a file that factory gates read. Without it, the hand gate would either jump the queue or wait outside it (see Alternatives). The AGENTS.md sentence has to change to name the ticket next to the ledger line. Core already creates the slot lock files themselves, so this is the same kind of write: state, not an artifact.

- **Writes before a WAIT / state in the git common dir.** Tickets and the urgent file are state like the slot locks and the main lock. They dirty no checkout, and they are never written in a tree, so no agent's Edit reaches them (R7 tests both trees stay clean). `urgent` asks no WAIT because it is the person's own command, like `hold`, which also asks none.
- **Autopilot.** It never sets urgent (R8). That joins the AGENTS list of things it never does, next to "never upgrades a change, moves a requirement…". Autopilot's gates still queue, at their own levels.
- **`factory.py` never imports `sdlc.py`, and core keeps copies, pinned.** The copies live in `factory_records.py` under `factory.py`'s names. They are pinned by `test_the_queue_copies_are_the_factorys`, which follows the pattern of `test_the_slot_copies_are_the_factorys` and `tests/test_modules.py`. No other core file names the ticket files.
- **The board writes nothing and serves `127.0.0.1` alone.** It opens locks read-only, never creates one, removes nothing, and builds rows with `textContent` (R16).
- **`status` is read-only.** It never clears a dead ticket (R9, R15).
- **The scripts run on Windows.** See R17. The lock modules stay imported inside their functions, and the new tests that can run there are marked `portable`.
- **One place the factory runs a host's command (`_run_check()`).** Untouched: the queue only decides when a gate enters it.
- **Parking and `SLOT_WAIT`.** Unchanged. A ticket that waits past `SLOT_WAIT` parks exactly as today and removes its ticket first.
- **Mechanism vs. policy.** Nothing host-specific is added, and no new config key, so `RETIRED_KEYS`, `TEMPLATE_READS` and setup are not touched.
- **`git.base` / `main`.** No git call is added that names a branch.

## Alternatives rejected

- **One queue file under a lock, rewritten by every waiter.** A gate killed mid-wait leaves its line in it for ever, and every reader would have to guess whether its pid is alive. A lock file for each ticket gets liveness from the OS, as the slots already do.
- **Checking liveness by pid (`os.kill(pid, 0)`).** It doesn't work the same on Windows, and a reused pid looks alive. The pid is kept only to show.
- **A dispatcher process that hands out slots.** The factory has no long-lived process outside its loops, and a daemon nobody started would be one more thing to die silently.
- **Pre-empting a running build gate for a landing.** The intent rules it out. A killed check also wastes its minutes and could leave the tree it was judging dirty.
- **Urgent as a frontmatter key, a `runs/` file or a `[factory]` setting.** Each is a file in a tree that a builder with Edit, or a change on its own branch, could set for itself.
- **`URGENT_AFTER` as a config key.** No host has asked for one, and a key means setup, REFERENCE and drift work. It is a constant pinned below `SLOT_WAIT`, and can become a key when someone needs it.
- **Recounting dependents on every poll.** That walks every worktree's `intent.md` four times a second for each waiter. A dependent opened mid-wait is rare, and the next gate counts it.
- **A hand gate that takes no ticket.** It would either keep polling the slots directly and jump the queue, which defeats the change, or wait until the queue is empty and starve behind a busy train.
- **Ordering by dependents before level.** A landing's tip gate holds back the whole train while the base branch moves. The intent puts landings first.

## Verification

Run without a person:
- `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict`, all green.
- `uv run --group dev pytest -q tests/test_gate_queue.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_hand_gate.py tests/test_modules.py`: all pass, and no existing test's expected stderr line had to change (R12).
- `uv run --group dev pytest -q -m portable`: passes, the new portable tests included (CI's Windows job runs these).

The person's check: on the next day with several builds and a train, at `gate_jobs = 1`:
- `sdlc.py status` shows a `Gate queue` with the train's tip gate first.
- A waiting build gate's stderr says its place.
- `factory.py urgent <id>` moves a build ahead of other builds but not ahead of the landing.
- The board's strip matches `status`.
- At the next retrospective, landing gates' `Waited:` figures should be lower than the 2026-11-22 run's 28 minutes behind builds.

