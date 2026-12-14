- KEPT: docs: C1: docs/REFERENCE.md:319: this change makes "every measured block adds the cores it used" to the machine history false, because a block that held under 2 seconds now adds no row. Say "every measured block that held 2 seconds or more adds the cores it used to".

## Notes

- **The code:** `_use_end()` in `plugins/factory/scripts/factory.py` now appends a history row only when `wall >= HISTORY_MIN_WALL`, which is 2.0. The diff updates the docstring and the factory README, but `docs/REFERENCE.md` line 319 still has the old sentence.
- **Why `untouched` doesn't apply:** the change didn't touch `docs/REFERENCE.md`, but the sentence was made stale by this change, so it isn't a pre-existing problem. `AGENTS.md` names that file as the host-facing contract.
- **Floor value:** 2.0 is still an open default (D1 in `decisions.md`). If the person picks another floor, this sentence and the README's must say the same number.
- **What I ran:** `git status`, `git diff` and reads and greps of the files above. I ran no tests and not the gate.
