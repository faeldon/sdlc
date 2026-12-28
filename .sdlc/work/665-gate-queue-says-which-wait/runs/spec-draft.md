---
id: 665
slug: gate-queue-says-which-wait
kind: spec
created: 2026-12-28
updated: 2026-12-28
---

# 665 — A wait in the gate queue says which kind of wait it is · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. R1. A gate ticket carries three new fields beside `cause`. `wait` says which wait it is, with its facts. `step` is the key of the step that waits (`STEP_LABELS`). `task` is an agent session's task, when its caller names one. `run_records.read_ticket()` returns them:
   - `wait` goes through `read_wait()`: its `kind` must be one of `WAIT_KINDS` and each fact must have its kind's type (numbers finite and 0 or more, names strings), or the wait is None.
   - `step` must be one of `STEP_LABELS`' keys, or it is None.
   - `task` must be a lowercase word of 24 characters or fewer, or it is None.

   A field that won't read never takes the ticket out of the queue. Check: `test_a_wait_that_wont_read_leaves_the_ticket` (`tests/test_gate_queue.py`, `portable`) fails if a malformed `wait`, `step` or `task`, or an unknown kind, makes `read_ticket()` return None, or makes any of the three come back other than None.
2. R2. `cause`, `TICKET_CAUSES` and `sdlc.py`'s and `board.html`'s `CAUSE_WORDS` keep their values and meanings. A ticket shows its cause's words whenever its wait can't be shown:
   - it has no `wait` (an older writer's);
   - its `wait` won't read, or names a kind this reader doesn't know;
   - its wait belongs to another cause than the ticket's.

   A wait belongs to a cause as follows. `deciding` belongs to no cause. `behind` and `turn-kept` belong to any cause. Every other slots kind belongs to `slots`, every memory kind to `memory`, every CPU kind to `cpu`. The fields `read_ticket()` returned before (change through `wide`) read the same with or without the new ones. Check: `test_an_older_ticket_reads_as_its_cause` (`tests/test_gate_queue.py`) fails if any of those tickets shows other than `slots full`, `memory pressure`, `cores reserved` or `cause unknown`. The existing `test_the_board_says_status_cause_words` passes as it is.
3. R3. Both `machine_pool._take_ticket()` and the hand gate's `_take_ticket()` write a ticket's first wait as `{"kind": "deciding"}`. Until its first check, `status` and the board show it as `deciding`. Check: `test_a_new_ticket_says_deciding` (`tests/test_gate_queue.py`, `tests/test_hand_gate.py`) fails if a ticket in its grace window shows anything else, or if one with no `wait` and no `cause` stops showing `cause unknown`.
4. R4. `run_records.slot_wait(queue, mine, free, slots, strict, holds)` is pure. It walks the queue once, in the same walk as `take_plan()`: both call one shared walk. It returns None exactly when `take_plan()` gives ticket `mine` its slots. Check: `test_slot_wait_agrees_with_take_plan` (`tests/test_gate_queue.py`, `portable`) runs a table of queues that covers:
   - a gate on its turn, a fit gate with no turn, an accept, an agent;
   - an agent with `wide`, with and without a gate in line;
   - `strict`;
   - a fit gate ahead waiting for cores.

   It fails on any queue where one function gives slots and the other a wait.
5. R5. When the plan gives no slots, `slot_wait()` names the wait. In order:
   - `turn-held`: a gate on its turn whose turn (slot 0) isn't free. It names slot 0's holder by change and step.
   - `behind`: its whole weight would fit in the free slots, but a ticket ahead has claimed them. It names the first such ticket by change and step, with that ticket's cause.
   - `turn-kept`: as `behind`, but the claim is the turn a fit gate ahead keeps while it waits for cores (370 D1).
   - `room-full`: an agent whose room has no free slot while the pool has one. It gives the room's size and says whether the room is the wide one.
   - `pool-full`: no slot in its range is free. It gives the pool's size and names the three holds with the most slots, by change, step and weight, with a count of the rest.
   - `short`: some slots are free but fewer than it needs. It gives `need` and `free`.

   Check: `test_each_slots_wait_names_itself` (`tests/test_gate_queue.py`, `portable`) has one case per kind, holds included. It fails if any case gets another kind or the wrong names.
6. R6. A step whose slots are owed to a step ahead records `behind` or `turn-kept`, whatever the memory and CPU readings say. Its `cause` is still written as today. Check: `test_a_step_behind_in_line_says_so_under_pressure` (`tests/test_machine.py`) fails if either of these records a memory or CPU wait, or if the step's `cause` changes from what today's code writes:
   - a step behind the head under a memory-pressure stand-in;
   - a fit step behind one waiting for cores.
7. R7. Admission is unchanged: which steps start and when, `cause`, the `machine-waits.jsonl` rows and their `pool` and `memory` seconds, and which expiry is raised. So `retro`'s and `tune`'s time-by-cause figures read the same. Check: the tests already pinning 317, 359 R2 and R10, 366 R6 to R9, 370 and 476 (`tests/test_machine.py`, `tests/test_gate_queue.py`) pass with no edit to their assertions.
8. R8. A memory wait's kind comes from the reading `_read_memory()` kept, and `outside_pressure()` is the rule that decides it:
   - `mem-outside` when `outside_pressure()` says so, with the outside process's name and bytes and the factory's own bytes;
   - else `mem-own` when `mem_wanted`, `mem_has`, `mem_own` and `mem_outside` all read, with own bytes and the machine's bytes;
   - else `mem-unread`.

   Each memory kind carries `critical: true` where the reading's `mem_critical` is true. Check: `test_each_memory_wait_names_whose` (`tests/test_machine.py`, from stand-in readings) fails on a wrong kind, a missing `critical`, or a process name that keeps a control character or runs past `PROCESS_NAME_CUT`.
9. R9. A CPU wait for a step admitted by fit takes the first of these that holds:
   - `cpu-behind`: cores are owed to a step ahead, and without them the step would fit. It names the first ticket ahead waiting for cores, with that ticket's declared cores.
   - `cpu-stalled`: PSI says the CPU is stalled. It gives the load and the usable cores.
   - `cpu-booked`: the reserved cores are at least the load. It gives the cores needed, the cores reserved, the usable cores, the load, any cores owed ahead, and the hold that declares the most cores, with the count of the others.
   - `cpu-busy`: none of the above. It gives the cores needed, the load and the usable cores.

   Check: `test_each_cpu_wait_names_itself` (`tests/test_machine.py`, with stand-in readings and holds) fails if any case gets another kind. Its cases include the 2026-12-28 one: load 3.0 of 18 cores, with one hold declaring 10.2.
10. R10. The wait is written in the same ticket rewrite as the cause (`_note_ticket()`, and the hand gate's copy of it), so a reader never sees a wait without the cause written beside it. When it's rewritten:
    - a slots kind, only when its kind changes or a change or step it names changes;
    - a memory or CPU kind, at each of its own polls.

    Check: `test_a_wait_is_written_when_it_changes` (`tests/test_machine.py`) fails if a slots wait that stays the same over many polls rewrites the ticket more than once, or if a change of kind isn't written by the next poll.
11. R11. Each ticket, and each hold, carries the step's key. The pure `run_records.step_label()` works it out from what `machine_slots()` already gets (`kind`, `step`, `level`, `size`) and two new keywords, `fallback` and `task`:
    - `round-check`: a gate at `normal`;
    - `landing-gate`: a gate at `land`;
    - `slow-gate`: step `build`;
    - `fallback`: the local run after a remote's exit 75, in a gate or in `check`;
    - `remote-check`;
    - `check`;
    - `precheck`;
    - `accept`;
    - `session`: an agent session, shown with its `task` when one is passed;
    - `screenshots`;
    - `small-command`, `suite-command`, `remote-command` or `command`;
    - `hand-gate`.

    `fallback` is passed only at the two fallback sites, and `task` only by `agent`'s hold. Check: `test_each_step_names_itself` (`tests/test_gate_queue.py`, `portable`, a table test) together with `test_a_fallback_says_so` (`tests/test_machine.py`, a fake remote that exits 75). Either fails on a wrong key, or on a fallback ticket that doesn't say `fallback`.
12. R12. `run_records.queue_order()` adds `urgent_by` to each ticket: `marked` when the person marked its change (the mark wins over age), `aged` when it has waited `URGENT_AFTER`, else None. Its order is unchanged. Check: `test_urgent_says_marked_or_aged` (`tests/test_gate_queue.py`, `portable`) fails on a wrong value, or on any change of order from today's.
13. R13. `sdlc.gate_queue()` gives each row `said` (from `run_records.wait_words()`, else the cause's words by R2), `step` (the label's words) and `urgent_by`. `status` prints each line in this order:
    - place and change;
    - kind, weight and step's words;
    - level, with `(marked)` or `(aged)` after `urgent`;
    - dependents and the wait;
    - `said`.

    `wait_words()` gives each kind its words as the table in *Design* sets them. Check: `test_each_wait_has_its_words` (`tests/test_gate_queue.py`, `portable`) runs `wait_words()` over every kind, and `test_status_says_which_wait` runs `status` over live tickets. Either fails on a word that differs.
14. R14. The board's Machine strip shows `said` and the step's words on each row, with the urgency on the row's hover. A waiting card's title is `said`. The card's icon still comes from the cause. Every node is built by `h()`. Check: `test_a_queue_row_says_which_wait` and an updated `test_a_machine_wait_is_one_line` (`tests/test_board.py`, node) fail if the row or the card shows the cause's words where `said` is given.
15. R15. The hand gate writes `deciding`, every slots kind through the same `slot_wait()`, and `mem-unread` for memory. It has no CPU wait, since it has no fit admission. Check: `test_the_hand_gate_says_which_wait` (`tests/test_hand_gate.py`) fails if a hand gate behind a fixed gate's turn records anything but `turn-held`, or if its memory wait records anything but `mem-unread`.
16. R16. `plugins/factory/MACHINE.md`'s *The causes*, `docs/REFERENCE.md`'s gate queue paragraph and `plugins/factory/README.md`'s *The gate queue* name the kinds of wait, `deciding`, the step on each row and why a row is urgent. Check: the change's `checks.md` section `## The docs name each kind of wait` greps all three for `cores booked`, `behind`, `deciding` and `fallback`.

## Design

**Where each part lives.** The ticket's format and its pure rules stay in `run_records.py`, the one reader both scripts load. That includes `WAIT_KINDS`, `STEP_LABELS`, `read_wait()`, `slot_wait()` and the walk it shares with `take_plan()`, `step_label()`, `wait_words()`, and `urgent_by` in `queue_order()`. `machine_pool.py` keeps what needs the factory's readings: `memory_wait(reading)` and `cpu_wait(...)`, both pure. It also keeps `_live_holds(where)`, which `_reserved_cores()` is rewritten to use, and the per-poll wiring in `machine_slots()`. `sdlc.py`'s hand gate calls `slot_wait()` and `step_label()` from `run_records` and writes through its own copy of the ticket rewrite, as `_note_cause()` does today. `status` and the board show the words `wait_words()` gives. Neither works a wait out.

**The ticket.** One example:
`{"change": …, "cause": "cpu", "step": "round-check", "wait": {"kind": "cpu-booked", "need": 10.2, "reserved": 10.2, "cores": 18, "load": 3.0, "owed": 0.0, "holder": {"change": "660-x", "step": "remote-check", "cores": 10.2}, "others": 0}}`.

Today's `read_ticket()` picks named fields only, so an older reader ignores the new ones and shows its cause words. An older writer's ticket has no `wait`, so a newer reader shows the same words (R2).

**The poll in `machine_slots()`.** Its loop and every admission branch stay as they are (R7). Each poll that leaves the step waiting does this:
1. It computes `slot_wait()` from the queue, the free slots and `strict` it already has.
2. When that gives `behind` or `turn-kept`, the step is waiting its turn. That's its wait, whatever the memory and CPU branches go on to read and write as `cause` (R6).
3. Otherwise the branch that decides the cause also decides the wait:
   - the memory branch, from `memory_wait()` of the reading `_read_memory()` left in `_LAST_READING`;
   - the CPU branch, from `cpu_wait()` of its `reading`, `reserved`, `owed`, `cores` and the holds;
   - the slots branch, from the `slot_wait()` result.

   That's why a wait's cause always matches the ticket's (R2).
4. `charge()` gains the wait as a second argument, and writes cause and wait in one `_note_ticket()` rewrite under the R10 rule.

Holds are read only for a kind that names them (`pool-full`, `turn-held`, `cpu-booked`), and for slots kinds at most once per `MEMORY_POLL`. A slot poll runs every 0.25 s and must not glob every hold each time.

`_waiting_cores()` keeps its sum. A sibling gives the first ticket ahead waiting for cores and its cores, for `cpu-behind`. `cpu-behind` applies when `max(load, reserved) + cores` fits without `owed`. `cpu-booked` applies when `reserved >= load`. The step's own numbers come from the same locals today's `waiting for cores` line prints. The stderr lines are unchanged.

**Step names.** `machine_slots()` gets two keywords, `fallback: bool = False` and `task: str | None = None`. `step` stays as callers pass it because it's `MACHINE_HISTORY`'s key (`measured_cores()`): renaming the fallback's step would split its measure from the gate's. The fallback sites are:
- `_held_run`'s second run after `REMOTE_FALLBACK_EXIT`, which sets `held["fallback"] = True`;
- `check`'s local run after `_remote_check()` returned None.

`agent_hold()` gains `task`, which `agent` passes. Autopilot's and a seed's sessions pass none and read `agent session`. The hold gets the same key, so a hold named in a wait reads as a step: `660's remote check`.

**Words** (`wait_words()`). A change is named by its leading digits, else by its whole name. GB are 2³⁰ to one decimal, as `status`'s `_gb()` gives them. Cores are to one decimal.

| kind | words |
| --- | --- |
| `deciding` | `deciding` |
| `pool-full` | `slots full: 18 of 18 held by 660's remote check (10), 657's round check (6) and 2 more` |
| `short` | `needs 13 slots, 5 free` |
| `room-full` | `agents' room full: 5 of 5 held`; wide: `small commands' room full: 17 of 17 held` |
| `turn-held` | `gates' turn held by 657's round check` |
| `behind` | `behind 661 in line`, plus `, which waits for memory` or `for cores` when the ticket ahead does |
| `turn-kept` | `behind 661's round check, which waits for cores` |
| `mem-own` | `memory pressure: the factory's steps hold 22.1 of 36.0 GB` |
| `mem-outside` | `memory pressure from outside: fseventsd holds 16.7 GB (factory 6.0 GB)` |
| `mem-unread` | `memory pressure (whose can't be read)` |
| any memory kind with `critical` | `critical memory pressure…` in place of `memory pressure…` |
| `cpu-booked` | `cores booked: needs 10.2, 660's remote check holds 10.2 of 18 (load 3.0)`; with several holds `…, 14.0 of 18 booked, the most by 660's remote check (10.2) (load 3.0)`; with `owed`, `; 0.9 owed to steps ahead` added |
| `cpu-busy` | `CPU busy: needs 10.2, load 15.4 of 18` |
| `cpu-stalled` | `CPU stalled: load 17.9 of 18` |
| `cpu-behind` | `behind 661, which waits for cores (needs 0.9)` |

The step words are `round check`, `landing gate`, `slow gate`, `fallback after a remote`, `remote check`, `check`, `precheck`, `acceptance checks`, `<task> session` or `agent session`, `screenshots`, `small command`, `suite command`, `remote command`, `command` and `hand gate`. A ticket with no `step` shows none.

**Showing it.** `gate_queue()` adds `said`, `step` and `urgent_by` to each row. `board.py`'s `_mark_machine_waits()` adds `said` to the card's `machine_wait`. In `board.html`, the row's `why` span holds `said` and the step's words follow the kind. The row's hover adds `urgent (marked)` or `urgent (aged)`. The card's title uses `said`. `CAUSE_WORDS` stays for the icon's label and for a row with no `said`. The strip's CSS already cuts a long reason short on one line, and the full words are on the hover.

**Edge cases.** A hold or ticket named in a wait may be gone by the next read. The words then name what was read, and a later poll rewrites the wait once the names change. A process name comes through `processes_of()`'s control-character drop and cut, and `read_wait()` drops and cuts again, as `read_reading()` does. The hand gate has no process reader, so it reads its memory waits as `mem-unread`.

### Boundaries

- **Always:** keep `cause` and the admission rules exactly, and fall back to the cause's words on anything unread.
- **Ask first:** any change to which steps start or when, the `machine-waits.jsonl` rows, or the park resources (`SLOT_BUSY`, `MEMORY_BUSY`).
- **Never:** wait expiries and parks, a build held on `depends_on`, the train's and autopilot's waits, and locks. These are out of scope, as the person said. No new config key, and no new file in the git common dir.
- **Ordering:** 664 edits `machine_pool.py` and `command-run`, and 661 edits `board.html` and `tests/test_board.py`. Whichever lands second rebases on the other. The person asked for this to be built after 661 lands.

## Contracts touched

- **`factory.py` never imports `sdlc.py`. Each reads the other's files with copies of its parsing, pinned by tests, and a run's records go through `run_records.py`** (AGENTS.md, *The factory*). Every new reader and rule is in `run_records.py`, which both load. The hand gate's rewrite is a copy of `machine_pool`'s, as `_note_cause()` is now, pinned by `tests/test_hand_gate.py`.
- **`run_records.py` is pure** (*Modules loaded by path*). `slot_wait()`, `read_wait()`, `step_label()`, `wait_words()` and `queue_order()` take values and return values. Holds are read by the callers.
- **A function lives in `machine_pool.py` only when it's a named entry of the pool or only code there calls it, and none is defined twice** (`tests/test_modules.py`, `test_no_record_reader_is_defined_twice`). `memory_wait()`, `cpu_wait()` and `_live_holds()` are called only there. `slot_wait()` is defined only in `run_records.py`.
- **The board builds every node with `textContent`** (*The board*). `said` and the step's words go into `h()` as text, and a process name is control-stripped twice.
- **The five writes made with no WAIT, and state never in a tree** (*Updates*). The ticket is already state in the git common dir, written through `_record_write()` and `_replace_json()` with `OSError` dropped. This adds fields, not files.
- **The scripts run on Windows.** No new import, and writes stay on the existing atomic writers with `newline="\n"`. `process_list()` is already None on Windows, which gives `mem-unread` there.
- **Two versions of the plugin's code in one run** (`.sdlc/REVIEW.md`). Another worktree's or a cached plugin's reader meets new tickets, and a new reader meets old ones. Both show the cause's words (R2), and `cause`'s values never change. A reader that knows `cause` but not `wait` never mistakes a new value for `cause unknown`.
- **A new rule blind to a kind already there** (`.sdlc/REVIEW.md`). R4's table covers every ticket kind: turn and no turn, accept, agent, wide, strict, and a fit gate waiting for cores.

No invariant needs to change.

## Alternatives rejected

- **Fold it into 664.** The person decided it's a change of its own. 664 is a narrow pool fix, and this one touches the ticket format both plugins read, `status` and the board.
- **New values for `cause`** (`cpu-booked` and the rest). Every older reader would show them as `cause unknown`. `cause` is also an input to admission: `_waiting_cores()` owes the cores of `cpu` tickets ahead, and `take_plan()` reads `cpu` for `strict` and for the kept turn. Redefining it would change who starts.
- **The subtraction: replace `cause` with `wait`.** Same objection: older readers and admission rely on `cause`. With `cause` kept, `wait` only describes.
- **Skip the memory and CPU reads for a step behind in line,** the most literal reading of "moves the decision ahead of the reads." Its `cause` would change from `memory` or `cpu` to `slots`. That moves seconds in `machine-waits.jsonl` from `memory` to `pool`, which changes retro's and tune's figures. It turns a `MemoryWaitExpired` into a `SlotWaitExpired`, which changes the park resource and `command-run`'s outside-pressure line. It also drops a fit step's declared cores from the steps behind it, which lets a light step start beside load the waiting gate will need. The words would gain nothing they don't already get from deciding the wait first.
- **Let `status` and the board work out the kind** from the tickets, holds and last reading. The intent rules this out. The facts are only in `machine_slots()`'s locals at the moment of the wait, and a reader comes later, on a reading another step took.
- **Two renderers, one in `sdlc.py` and one in `board.html`, pinned to each other.** One renderer, `wait_words()`, is simpler, and the board shows its string. `CAUSE_WORDS` stays pinned as it is today.
- **Rename the fallback's `step`.** That would split `MACHINE_HISTORY`'s measure, which `measured_cores()` keys by step. A flag says the same thing without that cost.
- **Rewrite the ticket at every poll.** A slots poll runs every 0.25 s, which would be four writes a second per waiting step for words that haven't changed.
- **A `critical` kind of its own.** It would hide whose pressure it is. Making it an attribute of each memory kind says both.
- **The hand gate reading whose memory it is.** That would copy the process list, the split and the factory's roots into `sdlc.py` for a step a person runs by hand. `mem-unread` is true there.
- **Name every holder.** A row is one line. Three by slots, then a count, keeps it readable.

## Verification

- `./check.sh` is green: ruff, the format check, `pytest --static`, the suite and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_gate_queue.py tests/test_machine.py tests/test_hand_gate.py tests/test_board.py tests/test_run_records.py tests/test_modules.py` passes, with each test R1 to R15 names among those collected.
- `uv run --group dev pytest -q -m portable` passes. R1, R4, R5, R11, R12 and R13's word test are marked `portable`.
- The tests R7 names pass with their assertions unedited. `git diff` on those tests shows no change to an assertion.
- The `checks.md` section `## The docs name each kind of wait` exits 0.
- **The person's own check:** with several factory builds queued, `sdlc.py status` and the board's Machine strip should show each row's step and a wait that names its kind, not one of the four cause words. A step behind another should read `behind …`, not `memory pressure` or `cores reserved`.

