
Resolved:
- **New file or a field on the wait rows?** A new file, `runs/machine-use.jsonl`. `factory_records.machine_waits()` reads a row with times but no `pool`/`memory` as an `unknown` wait, so use rows in that file would skew close's `wait_*`/`idle_*` splits and the retrospective's `machine.seconds`.
- **Is `ru_maxrss` a fair memory measure?** It is recorded, but only as the largest single process's peak. It is never summed and is null when the step didn't raise it; CPU is the main measure. A total across workers can't be had from `getrusage`.
- **Split an agent session's own time from its commands'?** Not in this change. `RUSAGE_CHILDREN` sums them, and per-command accounting belongs to 2026-12-13-20.

Left for you:
- **Naming a landing's build `build` (R7).** This also renames its rows in `runs/machine-waits.jsonl`, and `WAIT_STEPS` gains `build`. Without it, a landing's build and gate look like one kind of step. If you'd rather leave the wait rows exactly as they are, the use row could carry a separate field instead, at the cost of the two records naming the same step differently.
- **Dropped changes get no `Sdlc-Use` line (R12).** This matches `Sdlc-Lead` and `Sdlc-Spec`. Writing it on `Drop` commits as well would count machine time a dropped change spent, but the retrospective's `pipeline` doesn't read dropped changes today.
