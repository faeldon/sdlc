VERDICT: PASS

The rework made the kept change. `docs/REFERENCE.md:2033` now describes a Gate queue row as "its place, change number, kind and step, which wait it is and how long it has waited, its weight, level (with why it is urgent), dependents and folder on hover". That is the wording the review asked for. The example `1. 003 gate · memory pressure · waited 2m` stays as the shorthand, and the review allowed that.

## Notes
- **`## The docs name each kind of wait`** (the only check in `checks.md`): I expect it to pass. The check greps for `cores booked`, `behind`, `deciding` and `fallback` in `MACHINE.md`, `REFERENCE.md` and the factory `README.md`. I counted each phrase in each file with `grep -c` instead of running the check. All twelve counts are 1 or more. The lowest are `cores booked` (1 in each file) and `deciding` (1 in `MACHINE.md`).
- **Not run:** I ran no code path this round. The rework touched only `docs/REFERENCE.md`, and round 1's behaviour evidence still covers the code.

## Evidence
I read `docs/REFERENCE.md` lines 2028–2040 and confirmed the new description. I read lines 1995–2000, and the `status` paragraph there agrees with it. The round-2 gate record, `build/round-2.gate.md`, says `GATE: PASS`: `./check.sh --round`, scope round, exit 0. I did not rerun the gate. The `grep -c` pass over the three docs gave the counts above.
