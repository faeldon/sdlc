
**Open questions I answered:**
- **Does another change's `Close` count as register-only?** No, from the code. Close merges that change's own commits, which touch its code and its folder, before the `Close` commit that removes the folder and files the register. So the diff from the expected tip names more than the register, and the move is followed as today. The train's own `Close` commits were never moves, since `expected` follows them (`cmd_land_close()`, line 1874). A `Drop NNN-slug` record keeps `main`'s tree, so it changes no path and does count as register-only. Say if you want that narrowed to `inbox-commit`'s subjects only.

**For you to decide:**
- **Does a register-only move count toward `land.moves`?** The draft says no: R3 counts it separately as `register_moves`, so filing ideas never stops a train. The other choice is to count it, which keeps one bound on how often the base can move under a landing, but three ideas filed during a landing would then stop it, which the intent says to avoid. If you pick that, R3 flips and the rewritten test asserts the stop.
- **The tree-diff test.** It also lets a commit-and-revert pair, or a `Drop` record, through with no re-gate. The intent's wording ("new commits touch only the register") could be read as each commit's own paths. The spec chose the tree diff and records the per-commit reading under Alternatives rejected.
