- KEPT: code: C1: tests/test_machine.py:1366: the `portable` test asserts a use row exists using the real `resource` module. Windows has none, so `_children_usage()` returns None, no row is written and CI's Windows job fails. Use a stand-in for that first half, or drop that control.
- KEPT: test: C2: tests/test_machine.py:1366: the same defect as C1, so one fix answers both.
- KEPT: test: C3: tests/test_machine.py:1405: the "slots let go" probe can't fail. The check takes 4 of 6 slots and the `ui-agent` probe needs only 2, so it succeeds even if all 4 leaked. Assert that all 6 are free, after the gate half too.
- KEPT: test: C4: tests/test_machine.py:1328: no test lets an exception leave the `machine_slots()` block, so R3's "every way out" is unguarded. A plain call after `yield` would pass in place of `try/finally`. Add a raising case for both the pooled path and the `need == 0` path.
- KEPT: docs: C5: plugins/factory/README.md:352: "such a step" reads as only a step that waited adding a use row. In fact every step with a change folder that held its slots adds one.
- KEPT: docs: C6: docs/REFERENCE.md:2179 and plugins/factory/README.md:359: both say a hand-built change gets no use row and is left as it was. A `check` that waited past the grace first creates `runs/` through `_append_wait()`, and `_use_end()` then writes the row. Say so in both places.

## Notes

- I ran no tests; every change was settled by reading the code.
- C1 and C2: `tmp_path` isn't a git repo, so `machine_slots()` takes the no-pool path. That path still calls `_use_end()`, which writes nothing without `resource`.
- C3: `step_weight()` gives a check 4 slots of a 6-slot pool and a `ui-agent` 2.
- C4: the code is correct today, so only a test is missing. The exit 1, timeout and early-return cases in R3's named test all resume the context manager normally.
- C6: the wait row creating `runs/` is older behaviour, already noted in `notes.md`. Only this change's doc sentences need fixing here. The `_use_end()` docstring makes the same "leaves a hand change's folder as it was" claim and could be qualified in the same edit.
