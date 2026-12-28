VERDICT: PASS

Round 2 made the one kept change. `docs/REFERENCE.md` line ~2033 now reads "its place, change number, kind and step, which wait it is and how long it has waited, its weight, level (with why it is urgent), dependents and folder on hover". That matches the `status` description and MACHINE.md. The example `1. 003 gate · memory pressure · waited 2m` still uses the shorthand without the step. The kept change allowed that. Nothing else was reworked, so none of the earlier passes need redoing.

## Notes
- NIT: plugins/factory/scripts/machine_pool.py:~713: the CPU branch calls `_live_holds(where)` on every poll that reaches it. It could reuse the `MEMORY_POLL` throttle that `slots_wait` uses. {robustness S low}
- Done well: the docs now tell one story about the Gate queue row across `REFERENCE.md`, `MACHINE.md` and the `status` description.
- I ran no tests or commands beyond reading files.
