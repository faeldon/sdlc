- KEPT: docs: C1: plugins/factory/README.md:350-351: "a gate on its fixed weight never starts ahead of it" is true only under the default `gate_jobs`. With 2, the waiting fit gate keeps one free turn back and a fixed-weight gate behind it takes the other, so qualify the sentence with "under the default `gate_jobs`"

## Notes

- **What I read:** the spec, `decisions.md`, the README section and `take_plan()` in both copies. The fit gate waiting on `cpu` reserves only `slot_pick("gate", 1, ...)`, which is one turn.
- **What I ran:** a read-only call to `factory_records.take_plan()` on 10 slots, with a waiting fit gate of weight 2 ahead of a fixed gate of weight 3. `gate_jobs = 1` gave `None` and `gate_jobs = 2` gave `[1, 4, 5]`, matching C1.
- **Gate:** `build/round-2.gate.md` records `./round-check.sh`, `Scope: round`, PASS with exit 0. I did not run the gate, and I did not look up its test count.
- **Code:** this finding asks only for a doc edit. D1 asks to keep "a free turn", and the code keeps exactly one.
