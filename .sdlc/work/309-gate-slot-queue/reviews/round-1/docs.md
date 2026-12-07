VERDICT: CHANGES

- CHANGE: [context] plugins/factory/README.md:268: it says a `normal` gate that has waited 30 minutes counts as `urgent`, "so landings never starve builds". That is not true: `queue_order()` ranks every `land` ticket above every `urgent` one (spec R3, "still below `land`"), so a run of landing gates still goes ahead of an aged build gate. The edit: "A `normal` gate that has waited 30 minutes counts as `urgent`, ahead of fresher build gates however many changes wait on them, and still behind every landing's gate."

## Notes

- NIT: docs/REFERENCE.md:928: the hand gate is said to be ranked by its dependents and its wait, but a `factory.py urgent` mark on its change also moves it up (`_queue_at()` reads the marks). Add "or ahead of other `normal` gates when you mark its change urgent". {docs S low}
- NIT: docs/REFERENCE.md:753: the section on what the board shows doesn't mention the new gate queue strip. The factory README and `board.py`'s docstring do, so a short pointer there would be enough. {docs S low}

**For the person, outside the docs pass:** `intent.md` says aging exists "so landings can't starve builds for ever". The approved spec (R3) and the code keep an aged build gate below `land`, so aging only protects it from other build gates. The edit above describes the code as it is. If the intent's wording is what you want, that is a code and spec change, not a docs one.

**Done well:**
- The `AGENTS.md` edits are accurate and brief. "The one file core writes for the factory to read" is now two, autopilot's "never" list includes `urgent`, and the queue order points to `queue_order()` without restating it.
- The factory README's new *The gate queue* entry puts levels, tie-breaks, the printed line and the `urgent` command in one place, and `docs/REFERENCE.md` points to it.

**Read:**
- **Change files:** `intent.md`, `spec.md`, `plan.md`, `decisions.md`, `notes.md`, and the top of `build/round-1.gate.md` (PASS).
- **Diff:** `git status`, and the diff of `AGENTS.md`, `docs/REFERENCE.md`, `plugins/factory/README.md`, `scripts/` and `factory.py`. I did not read the test diffs.
- **Docs:** `AGENTS.md`, plus the parts of `docs/REFERENCE.md`, `plugins/factory/README.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md` and `docs/PROCESS.md` that my searches for gate, slot, queue, board and status turned up. I did not read those files end to end.
- **Commands:** greps only, including the timeout constants and the order `status` prints its sections in. `■ Needs you` still comes last, so `docs/REFERENCE.md` is still right there.
