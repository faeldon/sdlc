I couldn't make the fix: `plugins/factory/scripts/machine_pool.py` doesn't exist in this worktree, so I changed nothing and the tree is as I found it.

**Why the file is missing.** 491 added `machine_pool.py` after this change was built, and this branch was never moved onto the base. The landing gate failed on the train's stacked tree, where both changes meet. Its record, `build/land-1.gate.md`, shows the test now wants the new name: `AssertionError: machine_pool.py's docstring lacks ['run_records.py']`. Here the file isn't there to edit, and this round forbids git commands, so I can't move the branch myself. If I wrote the file from scratch, it would conflict with 491's own copy at the next stacking.

**The rename alone won't be enough.** I compared the base checkout's `machine_pool.py` with this branch's `scripts/run_records.py`. Ten functions are defined in both: `_whole`, `gate_turns`, `queue_order`, `read_hold`, `read_ticket`, `read_urgent`, `slot_pick`, `slot_range`, `step_weight` and `take_plan`. 491 moved these out of `factory.py`, the same functions this change removed from there. On the stacked tree they would be two copies, and this change also removes the tests that kept the copies in step. R5's test doesn't catch it because its list of factory files (`FACTORY_SIDE`) doesn't include `machine_pool.py`. The docstring also still says the copies are "pinned", which stops being true.

- FINDING: Once stacked on 491, `machine_pool.py` and `run_records.py` both define those ten functions, with nothing keeping them in step. This breaks R5's rule, but R5's test misses it because `FACTORY_SIDE` leaves out `machine_pool.py`. Fixing only the docstring would turn the gate green and leave the duplicates.
- DECISION: [blocking: scope] Move 495's branch onto the base (the factory's `fresh`) and widen this patch beyond the rename? Recommend moving it and widening the patch.
  - OPTION: move the branch onto the base, then patch fully — rename the name in `machine_pool.py`'s docstring and fix its "pinned" wording; delete the ten duplicates and read them as `factory.run_records.<name>`; add `machine_pool.py` to `FACTORY_SIDE` so R5's test sees it; and fix the old name in the docstrings of the tests 491 added. R5 holds and the gate goes green, but it is more than R1's words ask for.
  - OPTION: move the branch onto the base, then do the rename only — the smallest edit, and the gate goes green, but ten copies stay unchecked against R5.
  - OPTION: run the patch on the stacked tree instead of this worktree — no move needed, but a builder only edits its own worktree, so the factory would have to set that up.
  - WHY: R5 and the spec's goal of one reader, and the file has to be on this branch before any edit can reach it.

Nothing was built this round, so there are no `- BUILT:` lines.

- UNTESTABLE: none

## Evidence

```
$ test ! -e plugins/factory/scripts/machine_pool.py
$ uv run --group dev python -c "
import ast,pathlib
d=lambda p:{n.name for n in ast.parse(pathlib.Path(p).read_text()).body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
print(sorted(d('<path-to-clone>/plugins/factory/scripts/machine_pool.py') & d('scripts/run_records.py')))
"
```
