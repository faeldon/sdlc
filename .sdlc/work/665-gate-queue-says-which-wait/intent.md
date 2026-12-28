---
id: 665
slug: gate-queue-says-which-wait
tier: 2
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-28T10:47Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-34
depends_on:
serves: [O6]
origin: self
---

# 665 — A wait in the gate queue says which kind of wait it is

## Problem

The gate queue, under `status`'s machine section and on the board's Machine strip
(`sdlc.py` `CAUSE_WORDS`, printed near 17375; `board.html` `CAUSE_WORDS`, rows near 1568, card
`machineWait` near 1425), shows each waiting step with one of four words: "slots full", "memory
pressure", "cores reserved" or "cause unknown". The ticket carries only `cause` (`slots`,
`memory`, `cpu` or none; `run_records.read_ticket()`, `TICKET_CAUSES`), written by
`machine_pool.machine_slots()` and the hand gate's copy in `sdlc.py`. Each word hides several
waits, and the person can't tell them apart:

- On 2026-12-28, 661 and 659 sat at "cores reserved" on an idle machine (load 3.0 of 18) behind
  660's remote check, which had declared 10.2 cores it never used (bug 2026-12-28-33, change 664).
  The person read "cores reserved" as CPU in use; it was cores *booked* by another hold.
- `cpu` is any of: cores booked by other holds, the load itself, CPU stalled (Linux PSI), or a
  step that would fit but is behind one ahead owed cores (no overtaking).
- `memory` is any of: pressure the factory's own steps make, pressure from a process outside it
  (which waiting won't clear; `outside_pressure()` already tells it, but only command-run and the
  agent start read it), the critical level, or pressure whose holder can't be read.
- `slots` is any of: every slot held, a gate's share (3/4 of the pool) not free, the agents' room
  full while other slots are free, the gates' turn held by another gate, free slots owed to steps
  ahead in line, or the turn kept for a gate ahead that waits for cores.
- "cause unknown" is also what a step shows in its first quarter-second, before any check.
- Memory and CPU are read whenever the step's own room has a free slot, before the code knows those
  slots are owed ahead, so a step that only waits its turn can read "memory pressure" or "cores
  reserved".
- A row names its kind (`agent`, `gate`, `accept`) but not its step: a round check, a landing
  gate, the local fallback after a remote, a review, a small command. And an urgent row doesn't
  say whether the person marked it or it aged into urgency after 30 minutes.

## Outcome

- Each waiting ticket records which wait it is, its numbers and who holds things up, in a field of
  its own beside `cause`, written when the wait starts and again when its kind changes; `status`
  and the board read it and never work it out themselves.
- The queue's words tell the waits apart, for example:
  - "cores booked: needs 10.2, 660's check holds 10.2 of 18 (load 3.0)"
  - "CPU busy: needs 10.2, load 15.4 of 18"; "CPU stalled"
  - "behind 661, which waits for cores"
  - "memory pressure: the factory's steps hold 22.1 of 36 GB"
  - "memory pressure from outside: <process> holds 16.7 GB (factory 6.0 GB)"; critical where the
    platform names a level; "memory pressure (whose can't be read)"
  - "slots full: 18 of 18 held by …"; "needs 13 slots, 5 free"; "agents' room full: 5 of 5 held";
    "gates' turn held by 657's gate"; "behind 661 in line"; "behind 661's gate, which waits for
    cores"
  - "deciding" before the first check.
- A step whose slots are owed to a step ahead reads "behind … in line", never memory or CPU.
- Each row names its step (round check, landing gate, fallback, review, small command) and, when
  urgent, whether it was marked or aged.
- `cause` keeps its four values and meanings, so a ticket written or read by older code (another
  worktree's, a cached plugin's) still reads as today's words; tests pin both.

## Adds or removes

Adds a field to the machine ticket, the code that fills it at each poll, and the words `status` and
the board render from it; moves the "behind in line" decision ahead of the memory and CPU reads.
Removing nothing underneath would do this: the four causes are the whole of what the ticket says
today, and the facts each sub-kind needs are only in `machine_slots()`'s locals at the moment of the
wait. `cause` stays, unchanged, for older readers.

## Affected

- **Area:** the factory's machine pool and the run records both plugins read; `status` and the
  board's Machine strip.
- **Files & components:** `plugins/factory/scripts/machine_pool.py` (`machine_slots()`, the CPU and
  memory waits, `_reserved_cores`, `_waiting_cores`, `outside_pressure`), `scripts/run_records.py`
  (`read_ticket()`, `TICKET_CAUSES`, `take_plan()`), `scripts/sdlc.py` (the hand gate's ticket,
  `CAUSE_WORDS` and the queue's lines in `status`), `scripts/board.html` and `scripts/board.py` (the
  queue rows and the waiting card), their tests, and the docs that describe the queue
  (`plugins/factory/MACHINE.md`, `docs/REFERENCE.md`).
- **Downstream:** the person reading `status` and the board. `retro` reads a wait's `cause` for its
  time-by-cause figures and must read the same.
- **Contracts:** both plugins read the ticket through their own parsing, pinned by tests (*The
  factory* in AGENTS.md); `factory.py` never imports `sdlc.py`. The board builds every node with
  `textContent`.

## Constraints

- A ticket without the new field, or with a kind this reader doesn't know, reads as today's cause
  words.
- Which steps start, and when, is unchanged but for the "behind in line" ordering; no wait gets
  longer.
- Only the gate queue. Holds, parks, a build held on its `depends_on`, and locks are shown
  elsewhere and are out of scope.
- Change 664 (a remote check takes no slot) edits `machine_pool.py` and `factory.py`'s
  command-run: whichever lands second rebases on the other.

## Open questions

- ~~Does a ticket ahead in line show the holders by change and step, or by count only, when many
  hold the pool?~~ Resolved: the three holding the most slots by change and step, then `and N more` (spec R5).
- ~~Where does the step's name come from: `machine_slots()`'s caller passes it, or it is read from
  `what` and `level`?~~ Resolved: worked out from `kind`, `step`, `level` and `size`, plus new `fallback` and `task` keywords (spec R11).
- ~~Should the hand gate's ticket (`sdlc.py`) give the same detail, or only `deciding` and its
  memory and slots kinds, since it has no fit admission?~~ Resolved: `deciding`, every slots kind and `mem-unread`, no CPU kinds (spec R15).
