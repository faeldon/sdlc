I left the order as it is: 655 first, then 656.

- **No overlaps or dependencies.** Neither change touches the other's paths, and neither depends on the other, so either order can stack.
- **The two order rules point opposite ways.** 655 is smaller (+100 −46) but edits `tests/remote_gate.py`, which is on the base branch's sensitive list. 656 is larger (+240 −51) and changes `factory.py`, but none of its paths are sensitive.
- **Size decides it.** 655's risk is a test-only gate helper, and its sensitivity shows up as a signal at the landing either way. 656 is about two and a half times as large. Stacking the small change first keeps a bisect of a red tip short.

No change has become ready since the train began, so there is nothing to add.

RULING: CONTINUE
WHY: no overlaps or dependencies, so the order is free; 655 is small and its only sensitive path is a test helper, so it goes first and the larger 656, which changes factory.py, goes last
