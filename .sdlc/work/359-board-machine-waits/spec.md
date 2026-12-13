---
id: 359
slug: board-machine-waits
kind: spec
created: 2026-12-13
updated: 2026-12-13
---

# 359 — Show on the board when and why a change waits for the machine · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions checked in the code (base branch, this checkout):

- Every heavy step goes through `machine_slots()` (`factory.py`): `gate` and `check` (kind `gate`), `accept` (`cmd_accept`, kind `accept`, level `land`), `precheck` (`landing.py` `cmd_precheck()`, kind `accept`) and agent sessions through `agent_hold()` (kind `agent`/`ui-agent`; `ui-agent` becomes `agent` inside `machine_slots()`). The seed path and autopilot's own sessions hold slots under the names `seed-<id>` and `autopilot-<task>`, which have no change folder.
- A ticket is a JSON file plus a lock in the git common dir, and `read_ticket()` reads a fixed set of keys. `factory_records.py` keeps a pinned copy (`test_the_queue_copies_are_the_factorys`). `sdlc.gate_queue()` reads tickets read-only for `status` and the board: it opens each ticket lock read-only, and a free lock (a dead ticket) is taken and let go at once.
- Nothing records which slots are held, or by which kind of step. The only way to learn it today would be to try the slot locks themselves.
- The gate's tree comparison (`_changed_with_fork()`) already leaves out the change folders, so a record appended under `runs/` never changes a gate's verdict.
- Today only a gate's `Waited:` line keeps a slot wait, and it has no cause. `_ready_split()` reads the hand gate's `Waited:` as `slot`. `_idle_split()` reads the round gates' `Waited:` as `slot`.

R1. Both copies of `read_ticket()` (`factory.py` and `factory_records.py`) read a ticket's `cause`: `slots` or `memory` as written. A ticket with no `cause`, or any other value, reads with `cause: None`. The ticket itself still reads, so a cause never takes a ticket out of the queue. Checked by a new `tests/test_gate_queue.py::test_a_ticket_without_a_cause_still_reads`, and by the existing pin `test_the_queue_copies_are_the_factorys`.

R2. While `machine_slots()` waits, it rewrites its own ticket (atomically, through `_write_atomic()`) each time the reason it waits changes. The cause is `slots` when the slots it needs aren't free, and `memory` when it could take them but the machine reports memory pressure. Checked by `tests/test_gate_queue.py::test_a_waiting_ticket_names_its_cause`, which covers both causes with `_short_of_memory` stubbed.

R3. Recording never changes when a step starts. Writing a ticket's cause, a hold, the memory reading or a wait row (R4, R5, R9) never changes the queue's order or `take_plan()`'s inputs. An `OSError` from any of those writes is swallowed, and the step goes on. Checked by the existing queue tests in `tests/test_gate_queue.py` passing unchanged, and by a new `test_a_wait_that_cant_be_recorded_still_runs_its_step`, which makes every recording write raise and asserts the step runs and returns as before.

R4. Once `machine_slots()` holds its slots, it keeps a hold in the git common dir until the step ends, however it ends:
  - a JSON file under a new name `HOLD_NAME` (`sdlc-factory-gate-hold-<token>.json`), holding `change`, `kind`, `step`, `weight`, the slot numbers held and `since`;
  - a lock `HOLD_LOCK` held on an open descriptor, taken before the content is written.

  The factory alone removes a dead hold, the next time `machine_slots()` reads holds, as `_live_tickets()` clears a dead ticket. Checked by new tests in `tests/test_machine.py`: `test_a_step_holding_slots_says_so_and_clears_it` and `test_a_dead_hold_is_cleared_by_the_factory_alone`.

R5. Each time `machine_slots()` reads memory, it writes the reading to one file in the git common dir, `MACHINE_READING` (`sdlc-factory-machine-reading.json`): `pressure` (`true`, `false` or `null` for no reading) and `at` (a UTC stamp). Checked by `tests/test_machine.py::test_each_memory_reading_is_kept_for_the_board`.

R6. `sdlc.gate_queue()` gives each ticket's `cause` as `slots`, `memory` or `unknown`, and `status` prints it on each queue line. Checked by `tests/test_gate_queue.py::test_status_names_each_waits_cause`.

R7. A new read-only reader, `sdlc.machine_use(home)`, gives:
  - the pool's size, from the base branch's `[machine]` (`_machine_at()`);
  - the slots taken by live holds, in total and by kind of step;
  - the last memory reading from `MACHINE_READING`, or none.

  It opens each hold lock read-only and never creates one. It never opens a slot lock, removes no file and writes none. The board's `/state.json` carries it as `machine`. Checked by new tests in `tests/test_board.py`:
  - `test_the_band_shows_the_slots_in_use_by_kind`;
  - `test_reading_the_machine_writes_nothing`: the git common dir's listing and mtimes are the same before and after, and a dead hold is still there.

R8. Each card in `/state.json` whose folder name equals a live ticket's `change` carries `machine_wait`:
  - its place in `gate_queue()`'s order, counted from 1;
  - the ticket's `kind`;
  - `waited`, in seconds;
  - `cause` (`slots`, `memory` or `unknown`).

  A card with no live ticket has none. The page shows it on the card as one line built by `h()`, saying `slots full`, `memory pressure` or `cause unknown`. The band shows `machine` as the slots in use out of the pool, by kind, plus the last memory reading and when it was taken. Checked by `tests/test_board.py::test_a_card_says_its_step_waits_for_the_machine` for the state. The page's rendering is checked by `tests/test_board_browser.py::test_a_machine_wait_shows_on_its_card`, which skips without Chromium, so the person's look in Verification covers it too.

R9. A park on the machine is told apart from a park on a host resource. A gate parked past `SLOT_WAIT` on `SLOT_BUSY` or `MEMORY_BUSY` shows as `waited past the limit for the machine: <slots|memory>, retry …`. Any other park keeps `park_line()`'s words as they are. `factory_records.py` gets pinned copies of `SLOT_BUSY` and `MEMORY_BUSY`. Checked by `tests/test_board.py::test_a_park_on_the_machine_reads_apart_from_a_host_park` (the card and `status` share `park_line()`), and by a pin added to `tests/test_modules.py`.

R10. Each heavy step that has a change folder and waited past the grace (`said or short_said`, the same rule that makes `waited` non-zero) appends one row to the folder's `runs/machine-waits.jsonl` (`MACHINE_WAITS`). The row holds:
  - `step`: `gate`, `check`, `precheck`, `accept` or `agent`;
  - `kind`;
  - `since` and `until`, as UTC stamps;
  - `pool` and `memory`: seconds of the wait under each cause;
  - `took`: `true`, or `false` for a wait that ran out.

  A step that didn't wait writes no row. A step with no change folder (a seed, or autopilot's own session) writes none. A gate keeps writing its `Waited:` line as it does now. Checked by new tests in `tests/test_machine.py`:
  - `test_each_heavy_step_records_its_wait`, parametrized over the five steps;
  - `test_a_step_that_never_waited_records_nothing`;
  - `test_an_expired_wait_is_recorded`.

R11. `factory_records.machine_waits(text)` reads those rows. Its file name is pinned to `factory.py`'s. A row with neither `pool` nor `memory` counts its whole span as cause `unknown`. A row without both times, or with them out of order, is passed over. It never raises. Checked by `tests/test_machine.py::test_machine_wait_rows_read_old_and_odd_shapes` and the pin in `tests/test_modules.py`.

R12. `metrics.py` extends both splits:
  - `READY_CAUSES` and `IDLE_CAUSES` gain two timed causes, `pool` and `memory`, placed after the existing timed causes, so `checks`, `asked`, `train` and `decide` keep every instant they claim today.
  - The `Sdlc-Lead` line gains `wait_pool`, `wait_memory`, `idle_pool` and `idle_memory`.
  - The fields of each split still add up to their part.

  The module docstring's trailer contract is extended, never rewritten. Checked by new tests in `tests/test_metrics.py`: `test_machine_waits_split_ready_wait_and_idle` and `test_the_causes_still_add_up_with_machine_waits`.

R13. In `closing.py`, `_ready_split()` and `_idle_split()` take `pool` and `memory` spans from the branch's `runs/machine-waits.jsonl`. When that file is on the branch, the round gates' `Waited:` is no longer added to the idle `slot`, so no wait counts twice. The hand gate's `Waited:` stays `wait_slot`, as before. Checked by `tests/test_metrics.py::test_a_wait_recorded_twice_counts_once`.

R14. The retrospective reads the old lines and the new ones. `IDLE_SPLIT` (343's five fields) decides whether a line's idle is split, as `READY_SPLIT` already does for ready, so a `Close` commit from before this change is still split. The new causes' shares are taken over the lines that carry them. `READY_NAMES` and `IDLE_NAMES` name the new causes `the machine's slots` and `memory`. Checked by `tests/test_retro.py::test_a_line_without_machine_fields_is_still_split`.

R15. The retrospective's pipeline section reports the machine figures, from the rows each factory change committed (through `pipeline_counts()`):
  - for each step, the number of waits and the spread of their seconds;
  - the seconds under `pool`, `memory` and `unknown`;
  - which cause dominates: `slots`, `memory`, or `none` when nothing waited;
  - the count of changes, null rather than 0 when there's nothing to divide by.

  Checked by `tests/test_retro.py::test_the_retro_counts_machine_waits_by_step_and_cause`.

R16. The board, `status` and the retrospective write no file and take no slot lock. `tests/test_board.py::test_reading_the_machine_writes_nothing` (R7) checks this, alongside the existing tests of the board's read-only routes.

R17. The docs say what the change did:
  - `AGENTS.md` (the factory paragraph: core reads the holds and `MACHINE_READING`);
  - `docs/REFERENCE.md` (the new trailer fields and the board's band and card);
  - `plugins/factory/README.md` (holds, the cause, `runs/machine-waits.jsonl`);
  - `scripts/metrics.py`'s docstring.

  Checked by the gate's `tests/test_feature_map.py` and the existing doc pins passing, and by the review's grep for stale claims.

## Design

**What a waiting step publishes (factory side).** `machine_slots()` gains two keyword arguments: `step` (the command's name, for the row) and `record` (the change folder, or None). Callers pass them:

| Caller | `step` | `record` |
|---|---|---|
| `cmd_check` | `check` | the change folder |
| `_gate_step` | `gate` | the change folder |
| `cmd_accept` | `accept` | the change folder |
| `landing.cmd_precheck` | `precheck` | the change folder |
| `agent_hold` (from `agent`) | `agent` | the change folder |
| seed path, autopilot's own sessions | `agent` | None |

Inside its loop, it keeps a running `cause` and splits the elapsed time into `pool` and `memory` seconds, charged at each poll to the cause that poll decided. When the cause changes, it rewrites its ticket with `cause` (R2). Each memory read writes `MACHINE_READING` (R5). Once it holds its slots, it drops the ticket as today and takes a hold (R4), shaped like `_take_ticket()`/`_drop_ticket()`. Before yielding, and also before raising on an expired wait, it appends the row (R10) when it waited. Every recording write is wrapped so that an `OSError` is dropped (R3). The yield's `(k, waited)` stays as it is, so `Waited:` is unchanged.

Dead holds are cleared in the same pass that clears dead tickets, in `machine_slots()` alone. `sdlc.py`'s hand gate (`_hand_slot()`) is left as it is: its ticket carries no cause and it takes no hold, so the board shows its wait as `cause unknown` and doesn't count its slots in the band. (Open question below.)

**What core reads (read-only).**
- `factory_records.py` gains pinned copies of `HOLD_NAME`, `HOLD_LOCK`, `HOLD_GLOB`, `MACHINE_READING`, `MACHINE_WAITS`, `SLOT_BUSY`, `MEMORY_BUSY` and `read_hold()`, plus the reader `machine_waits()`. `read_ticket()` gains `cause`.
- `sdlc.py` gains `machine_use(home)`. It lists the holds, checks each one's liveness with the existing `_ticket_alive()` (read-only open, never created) and never clears one. It reads `MACHINE_READING` and takes the pool's size from `_machine_at()`. `gate_queue()` adds `cause`.
- `board.py` puts `machine` in `state()` and a new `_mark_machine_waits(changes, queue)` beside `_mark_waits()`, matching a card by its exact folder name, since a ticket's `change` is that name.
- `board.html` gets a `machineBand()` line in the gate-queue strip's region, and one line on the card. Both are built by `h()`.
- `park_line()` gets the machine-park wording (R9). It's one function, so `status` and the card stay the same.

**Measuring.** `closing._ready_split()` adds `pool`/`memory` spans to its `timed` dict from `machine_waits(show(MACHINE_WAITS))`. `_idle_split()` does the same through `factory_records.idle_waits()`, which also returns the spans, and drops `slot` from round gates when the rows file is present (R13). `metrics._claim()` takes the timed causes by name instead of the slices `[:3]`/`[:2]`. The retro's `pipeline_counts()` returns the rows, and `_pipeline()` summarizes them (R15).

**Edge cases.**
- An older factory's ticket has no cause: it reads as `unknown`.
- An older change has no rows: its trailer has no machine fields, and the retro passes over it for those causes only.
- A wait that switches between slots and memory has its seconds split between the two.
- With no git common dir, `machine_slots()` yields `(None, 0.0)` as today, and nothing is recorded.
- Two writers to `MACHINE_READING`: last write wins, through atomic replace.

## Contracts touched

- **The board writes nothing and takes no lock beyond trying one** (`AGENTS.md`, *The board*; intent constraint). Core never opens a slot lock. It learns what's held only from holds the factory publishes. A hold's lock is tried the way `gate_queue()` already tries a ticket's: opened read-only, never created, and a free one (its holder gone) taken and let go at once. No live step ever waits on a hold lock, so trying one can't delay a step. Note: the intent's "never taking" is read as this existing practice. A stricter rule (never try a lock at all) would leave a dead hold indistinguishable from a live one.
- **`factory.py` never imports `sdlc.py`, and core reads the factory's files only through `factory_records.py`'s pinned copies.** Every new name core reads gets a copy pinned by test. `AGENTS.md`'s factory paragraph, which lists exactly what core reads in the git common dir, has to name the holds and `MACHINE_READING`. That's a doc update in this change, not a policy change.
- **`metrics.py` stays pure, and its trailer and events are extended, never redefined.** The new fields are added. The new timed causes come after every existing timed cause, so an instant `checks`, `asked`, `train` or `decide` claims today stays theirs. `wait_slot` keeps meaning the hand gate's `Waited:`. `idle_slot` keeps meaning the round gates' `Waited:` for a change without rows; for a change with rows, those waits move to `idle_pool`/`idle_memory`, and `rest` shrinks by what they take. That's a narrowing of what goes into `idle_slot`, flagged here for the reviewer: the alternative is counting a wait twice.
- **Writes before a WAIT.** The ticket, hold and reading files are state in the git common dir, like the tickets and slot locks the factory already writes. The rows go in the change's own `runs/`, as `runs/land-times.jsonl` and `runs/ready-waits.jsonl` already do. Core gains no write.
- **The scripts run on Windows.** Every new file is written with `newline="\n"`, and every lock goes through the existing `_try_lock()`/`_unlock()`. No module that exists on one platform only is imported at the top.
- **The base branch.** The pool's size comes from the base branch's `[machine]` (`_machine_at()`), never from the change's own config.

## Alternatives rejected

- **The board tries the slot locks itself.** That's simplest, but taking a free slot lock even for an instant makes a step's `_try_lock()` fail that poll, so the step waits another `SLOT_POLL` and its plan can change. That breaks "recording never changes when a step starts".
- **Keep a holding step's ticket alive, marked `holding`.** `take_plan()` would read it as a step still in line and give it slots again. Changing the queue's meaning to save one file isn't worth the risk.
- **The board reads the machine's memory on each poll.** It would start a `sysctl` subprocess every poll from a read-only server, its reading wouldn't be the one a wait decided on (which is what the Outcome asks for), and the test suite's `NO_MEMORY_READING` switch would need to reach the board too.
- **A line in each step's existing record instead of a rows file.** Agent sessions, `check` and `precheck` have no per-step record that would hold it: `check` writes none, and an agent's `costs.jsonl` row is written when the session ends. One JSONL like `ready-waits.jsonl` serves all five steps and stays out of the vouched records' shape.
- **Fold the new waits into `wait_slot`/`idle_slot`.** That would redefine fields older `Close` commits already carry, so the retro would mix two meanings under one name.
- **Put `pool`/`memory` ahead of `train` in the claim order.** A machine wait inside a train would count as the machine's, which is more precise, but `wait_train` would then mean less than it did. The retro's per-step figures (R15) read the rows directly, so they get the machine's full time either way.

## Verification

- `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict` all pass. Healthy output ends with pytest's `passed` line (Chromium-dependent tests may show `skipped`) and the validator reporting no errors.
- `uv run --group dev pytest -q tests/test_gate_queue.py tests/test_machine.py tests/test_board.py tests/test_metrics.py tests/test_retro.py tests/test_modules.py`: all pass.
- `uv run --group dev pytest -q -m portable`: passes. Run it so the new files' writes are covered by the Windows set.
- **The person's look**, which no unattended check gives:
  1. Start two factory builds at once with `[machine] slots` small, and run `sdlc.py board`.
  2. A waiting change's card should show `waiting for the machine: place N · <kind> · <time> · slots full`.
  3. The band should show `K of S slots in use` by kind, plus the last memory reading and its time.
  4. Under real memory pressure, the cause should read `memory pressure`.
  5. A gate parked on a host's `[park] exit` should still read `parked on <resource>, held by …`.
- After closing such a change: `git log -1 --format=%B` on its `Close` commit should show `wait_pool=`/`wait_memory=` and `idle_pool=`/`idle_memory=` among the `Sdlc-Lead` fields, and the next `/sdlc:retro` should report the machine figures by step.

