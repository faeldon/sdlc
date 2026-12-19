---
id: 464
slug: machine-strip-reads-cpu-and-memory-alike
tier: 2
impact: patch
stage: shipped
created: 2026-12-19
opened: 2026-12-19T10:07Z
updated: 2026-12-19
shipped: 2026-12-19
idea: [2026-12-19-21, 2026-12-19-22]
depends_on:
serves: none
origin: self
fixes: [2026-12-19-21]
---

# 464 — The Machine strip reads CPU and memory alike, on one line, with one bar as wide as its meter

## Problem

**The CPU bar stops short of the slot meter on a machine with more than ten slots (2026-12-19-21).**
`.cpu-bar` in `scripts/board.html` has a fixed `max-width: 286px`, about ten slots' width, while
the meter's cells (`.meter .cell`, `flex: 1 1 0; max-width: 28px`) grow with the slot count: on a
machine with 18 slots the meter is about 538px wide and the bar stops near its middle, so its full
width no longer lines up with the last slot and the load reads as smaller than it is. Seen on a
board with `cpu 50.6/18`. The cap came in with 455-board-reads-at-a-glance.

**CPU and memory can't be read the same way (2026-12-19-22).** `machineLine()` shows CPU as demand,
`cpu <load>/<cores>`: the 1-minute load average (`cpu_reading()` in
`plugins/factory/scripts/factory.py`) over the usable cores, which passes the cores when work
waits (`cpu 43.4/10`), with no unit. Memory is only `mem ok` or `mem pressure`, the yes-or-no that
`_read_memory()` keeps in `MACHINE_READING` from `memory_pressure()` (macOS's
`kern.memorystatus_vm_pressure_level` of 2 or more, Linux PSI or `MemAvailable`, Windows' memory
load). A used-over-total memory figure wouldn't fix it: memory in use never passes the total,
since the machine compresses and swaps the excess, so it would hide the overflow the CPU figure
shows. On this machine at one reading the kernel said warn while `kern.memorystatus_level` said 49%
available: wired 5.2 GB, anonymous 11.3 GB, the compressor holding 19.3 GB in 10.5 GB of RAM and
0.2 GB swapped, about 36 GB wanted of 32. Nothing on the strip says so.

**The bar's meaning isn't said.** The slot meter is what the factory handed out to its own steps,
by weight; the bar is what the machine carries, every process included. The two disagreeing is the
useful signal (6 of 10 slots used at `cpu 43.4/10`), but the strip doesn't say which is which.

## Outcome

- The memory reading kept beside the CPU one also holds memory **wanted** and **has**, in bytes,
  each platform's own figures: macOS wired + anonymous + the compressor's stored pages (`vm_stat`)
  plus swap used, over `hw.memsize`; Linux `MemTotal − MemAvailable` plus swap used, over
  `MemTotal`; Windows the commit charge over physical memory. A platform or a failure with no
  figure leaves them out, as today's reading leaves out what it can't read. The wait rule is
  unchanged: a gate waits on the kernel's pressure level, never on a ratio.
- The strip's heading line stays one compact line: `Machine` on the left and, right-aligned to the
  slot meter's right edge, `cpu 4.3× · mem 1.1×`, each wanted over has. Each is muted under 1× and
  in the wait colour past it, memory's also while the kernel reports pressure and stronger at its
  critical level; the age is shown only once the reading is stale (`cpu stale · mem stale`). Each
  figure's hover gives its units and parts (`42.7 threads runnable on 10 cores`, `36.0 GB wanted of
  32: 16.5 in use, 19.3 compressed into 10.5, 0.2 swapped`) and when it was read.
- Under the meter, one thin bar, exactly as wide as the meter at any slot count, full at 1×, filled
  to the higher of the two ratios and coloured by the resource that binds, its hover naming it and
  saying that the meter is what the factory handed out and the bar what the machine carries.
- Tests pin: the bar and the meter end together at 10 and at 18 slots; the ratios and their
  colours from readings under, at and past 1×, under pressure and stale; each platform's figures
  parsed from fixed text; and `status`'s `Machine` line says the same figures.

## Adds or removes

Adds two figures to the machine reading and changes how the strip draws it; removes the fixed bar
width and the `mem ok` / `mem pressure` words. Nothing underneath does the job instead: the reading
holds no memory amount today, and the bar's cap is a constant the meter's width doesn't reach.

## Affected

- **Area:** the factory's machine reading, core's copy of it, and the board's Machine strip.
- **Files & components:** `plugins/factory/scripts/factory.py` (`memory_pressure()`,
  `_read_memory()`, `MACHINE_READING`), `scripts/sdlc.py`'s pinned copies (`memory_pressure()`,
  `machine_use()`, `status`'s `Machine` line), `scripts/factory_records.py` (its reading of
  `MACHINE_READING`), `scripts/board.html` (`machineLine()`, `.cpu-bar`, `.meter`), and their tests
  (`tests/test_hand_gate.py`'s pins, the board's node tests).
- **Downstream:** the person reading the board and `status`; the gate's wait rule reads the same
  pressure as now.
- **Contracts:** `factory.py` never imports `sdlc.py`, and core reads the factory's files with
  pinned copies in `factory_records.py` alone; the board builds every node with `textContent`;
  the scripts run on Windows (no platform module at the top, `encoding="utf-8"` on every
  subprocess).

## Constraints

- A gate's wait stays the kernel's pressure level; no ratio of ours ever admits or holds a step.
- Reading memory stays cheap and never fails a step: a figure that won't read is left out.
- `NO_MEMORY_READING` keeps the suite's tests off the machine's real memory.

## Open questions

- ~~Is `vm_stat` (a subprocess) acceptable for macOS's figures, or should they come from a sysctl
  or `host_statistics64` without one?~~ Resolved: `vm_stat` and one `sysctl`, each with a 5-second timeout, any failure leaving the figures out (spec R2).
- ~~Should the recorded figures be bytes, or GB rounded for display only?~~ Resolved: whole bytes in the reading, GB for display only (spec R3, R7).
- ~~Does each step's peak memory in the machine history (the entry's later step) belong here, or in
  a change of its own?~~ Resolved: a change of its own, not this one (spec's questions).
