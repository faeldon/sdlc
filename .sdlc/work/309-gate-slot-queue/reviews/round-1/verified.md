- KEPT: code: C1: plugins/factory/scripts/factory.py:1754: `gate_slot()` now reaches `_change_trees()` through `gate_dependents()`, and its unguarded `read_text` lets one unreadable or vanished `intent.md` in another worktree crash this change's gate or `check`. Skip that tree, as `_hand_dependents()` does, and test it with a non-UTF-8 file.
- KEPT: test: C2: tests/test_hand_gate.py: no test fails if `sdlc.py`'s `_queue_at()` ignores the urgent file (R14). The urgent tests use the factory's `gate_queue_at()`, and the status and board tests set no mark.
- KEPT: test: C3: tests/test_hand_gate.py: no test checks that `_hand_slot()` removes its ticket on `SlotTimeout` or `MemoryTimeout` (R14), or that it clears a dead ticket ahead of it (R9).
- KEPT: test: C4: tests/test_hand_gate.py: the waiting hand gate's ticket is checked for `change` and `level` only, so `_hand_slot()` writing `dependents` as 0 would pass (R14). Give it a dependent and assert the count.
- KEPT: test: C5: tests/test_gate_queue.py: `test_a_waiting_gate_says_its_place` changes only the place, so nothing tests that a change of level alone prints a new line (R13).
- KEPT: ux: C6: plugins/factory/README.md:274: `factory.py urgent <NNN>` can't be typed as written, and the README never says how to run it, though the spec's Design says it does. Give the runnable `uv run --quiet --script …/scripts/factory.py urgent <NNN>` line and its `--clear` form, how to find the path, and that it runs from the repo.
- KEPT: docs: C7: plugins/factory/README.md:268: "so landings never starve builds" is false, because `queue_order()` ranks every `land` ticket above an aged `urgent` one (R3). Say an aged build gate goes ahead of fresher build gates and still behind every landing.

## Notes

- I ran only read commands (`git status`, `git diff`, `grep`, `cat`) and no tests. Each claim could be settled from the code and the existing tests.
- The gate record `build/round-1.gate.md` says PASS.
- C1: `_change_trees()` is also what `dep_states()` reads. If the skip goes inside it, a change with an unreadable intent would show there as `unknown` instead of crashing. The builder should choose that knowingly, or limit the skip to the path `gate_dependents()` uses.
