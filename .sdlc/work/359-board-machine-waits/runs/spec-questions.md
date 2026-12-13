
Resolved:
- **Does the band's memory reading come from the last wait or from the board reading memory itself?** From the last wait. The Outcome asks for "the memory reading the last wait decided on". `machine_slots()` writes each reading to `MACHINE_READING` in the git common dir, and the board only reads that file. Reading memory on each poll would put a subprocess in a read-only server and show a reading no wait used.
- **A new record file, or a line in each step's record?** A new file, `runs/machine-waits.jsonl`. Agent sessions, `check` and `precheck` have no per-step record that could hold the line, and a JSONL row matches `ready-waits.jsonl` and `land-times.jsonl`. The gate keeps its `Waited:` line, which the retro's gate spreads already read.
- **Does a row under `runs/` affect the gate's tree check?** No. `_changed_with_fork()` leaves out the change folders.

Left for the person:
- **The hand gate (`sdlc.py gate`).** Should it also write a cause on its ticket and take a hold? As drafted it doesn't: its wait shows as `cause unknown`, and its slots don't count in the band while it runs. Including it means core writing two more factory-shaped files (`AGENTS.md` lists exactly two today), which is a contract widening. Leaving it out keeps core's writes as they are.
- **Claim order.** As drafted, machine waits inside a train count as `wait_train` in the trailer (the existing meaning kept). If you'd rather the trailer give the machine those instants, `pool`/`memory` go before `train`, and `wait_train` means "a train under way, not waiting on the machine" from this change on.
- **`idle_slot` narrowing.** For a change with rows, the round gates' waits move from `idle_slot` to `idle_pool`/`idle_memory`. Confirm that's an acceptable extension rather than a redefinition.
- **Nits.** The intent names none, so none are taken in.
