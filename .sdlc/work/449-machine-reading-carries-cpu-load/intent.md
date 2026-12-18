---
id: 449
slug: machine-reading-carries-cpu-load
tier: 1
impact: patch
stage: shipped
created: 2026-12-18
opened: 2026-12-18T12:07Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-18-19
depends_on:
serves: [O6]
origin: self
---

# 449 — The machine reading carries the CPU load

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A step admitted by measured fit waits while the cores in use plus its fit exceed the usable cores
(366: the 1-minute load average, and on Linux CPU PSI `some avg10` of 50 or more as a veto). But
`sdlc-factory-machine-reading.json`, the one reading the factory leaves in the git common dir for
`status` and the board, holds only memory pressure: `_read_memory()` in
`plugins/factory/scripts/factory.py` writes `{"pressure": …, "at": …}` and nothing else, and
`factory_records.read_reading()` reads those two keys.

So `status` and the board can say `cores busy` on a waiting ticket without ever showing the load
behind it. On 2026-12-18, with factory steps running, the 1-minute load was 11.7 on a 10-core
machine, a figure read by hand from `os.getloadavg()`. The reading file held
`{"pressure": false, "at": …}` alone at the time, so all the board's strip could say of the
machine was that memory had no pressure, which reads as a machine with room.

## Outcome

- With a CPU reading, `sdlc-factory-machine-reading.json` holds, beside `pressure` and `at`, the
  1-minute load average, the usable cores, and whether CPU PSI said stalled (Linux alone; false
  elsewhere), each as the factory read it for that reading.
- With no CPU reading (Windows, which has no load average; `SDLC_NO_CPU_READING=1`; a reading
  that fails), the file holds no CPU figures, and nothing downstream shows any: no `cpu` words in
  `status` or on the board, never a zero or a dash standing in for a number.
- `factory_records.read_reading()` gives the three figures when the file has them, each checked
  as `read_hold()` checks `cores` (a finite number of 0 or more, a whole number of 1 or more for
  the cores, a bool for the stall), and none for a file from an older factory, which still reads.
- `sdlc.py status`'s `■ Machine` line, while it prints, ends with `cpu <load>/<cores>` to one
  decimal (`cpu 11.7/10`), and says `stalled` when PSI did.
- The board's Machine strip shows the same `cpu <load>/<cores>` beside its memory words, from
  `/state.json`'s `machine.reading`.
- A test writes a reading with CPU figures and one without, and reads each back through
  `machine_use()`, `status` and the page's `machineLine()`.
- **Moves O6:** a person away from the terminal sees why a factory step waits on cores, with the
  figure it waited on, and needn't open a shell to decide whether the machine or the factory is
  the cause.

## Adds or removes

Adds three keys to a file the factory already writes, and a few words to one line of `status`
and one line of the board. Removing something wouldn't do it: the cause word `cores busy` is
right, and the figure behind it is read at admission and thrown away. The reading is taken where
one is already taken, so it adds no new poll and no new file.

## Affected

- **Area:** the factory's machine pool (writer), core's read of it, `status` and the board.
- **Files & components:** `plugins/factory/scripts/factory.py` (`_read_memory()`'s write, with
  `_read_cpu()` and `usable_cores()`); `scripts/factory_records.py` (`read_reading()`);
  `scripts/sdlc.py` (`cmd_status`'s `■ Machine` line; `machine_use()` passes the reading through
  as it does now); `scripts/board.html` (`machineLine()`); `tests/test_machine.py`,
  `tests/test_gate_queue.py`, `tests/test_board.py`; `docs/REFERENCE.md` and
  `plugins/factory/README.md`, where each describes the reading.
- **Downstream:** a person reading `status` or the board. `status --json`'s `machine.reading`
  gains keys; nothing in the plugin reads them to decide anything.
- **Contracts:** core never imports `factory.py`; it reads the file through
  `factory_records.py`, whose copies of the factory's names are pinned by
  `tests/test_modules.py`. The board writes nothing.

## Constraints

- Admission is unchanged: when a step starts, what it waits on and the order of the queue. The
  figures are a record of a reading, never an input to one.
- Recording never stops or delays a step: the write stays inside `_record_write()` with its
  `OSError` dropped, and a failed CPU reading writes the memory reading alone.
- An older factory's file (no CPU keys) and a newer one's read by an older core both still work.
- No subprocess for the reading (366 R3), and none in the tests: `SDLC_NO_CPU_READING` stays set
  for every test not marked `real_cpu`, so tests that need figures stand in for the reading.
- The board builds the node with `textContent`, as every node.
- The board redesign (seed 2026-12-18-18) rebuilds the strip this line sits in and shows the CPU
  figure "when the reading has it". Keep the page's edit to `machineLine()` alone, so whichever
  lands second has one small place to carry over.

## Open questions

- The reading is written when a step reads memory as it takes its slots, so with nothing running
  the figure is as old as its `at`. Is the stamp beside it enough, or should a stale figure be
  left out? The Approach keeps it with its stamp, as memory's is kept today.

## Approach

In `_read_memory()`, read the CPU once with `_read_cpu()` and, when it gives a reading, add
`load`, `cores` (`usable_cores()`) and `stalled` to the JSON it already writes; with none, write
what it writes today. Extend `read_reading()` to return `load`, `cores` and `stalled`, each None
unless well-formed. In `cmd_status`, append ` · cpu <load>/<cores>` (and `, stalled`) to the
`■ Machine` line when the reading has both numbers. In `board.html`'s `machineLine()`, add the
same words after the memory words. Update the two docs' sentences on the reading. Tests: the
writer with a stand-in CPU reading and with none; `read_reading()` on good, missing and malformed
keys; `status`'s line and the page's `machineLine()` source with and without figures.
