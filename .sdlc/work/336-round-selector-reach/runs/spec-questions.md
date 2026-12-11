
Resolved from the code:
- **Can the window's rounds be replayed cheaply?** Partly. Gate records are committed with each change (`cmd_gate()`'s docstring), so the failing test files are in history. The round trees are not, because `round-<N>.files` holds hashes (`cmd_snapshot()`) and no agent commits. R6 therefore replays each change's landed diff, which errs toward picking, and keeps the cases as test data so the gate holds the bound from then on.
- **Should rule (e) wait for an entry point?** Yes, where the code can tell (R4). Only `scripts/sdlc.py`, `plugins/factory/scripts/factory.py` and the `.sdlc/*.py` tools define a top-level `main()`. A module loaded by path, or a tracker reached through a call's result (which `_root_name()` can't follow), keeps rule (e) on any change.
- **Which narrowing?** A mix: depth 2, a hub stop by measured fan-in, and quoted names only in argv positions. Depth alone can't cut a change to a hub, a hand-kept list goes stale, and the quote rule is what gives `cmd_ready` 10 files from 2 callers.

Left for the person:
- **The acceptable miss rate.** The draft sets at most a fifth of the window's real failures (R6). A lower bar keeps more reach and saves less time. A higher one saves more, and each miss costs an ejection and a fix at the landing tip.
- **The R5 bounds.** The draft sets half of each before-count, before any measuring. Say if you'd rather set them after a measured first pass.
- **`CALLER_DEPTH = 2` and `HUB_READERS = 10`.** These are defaults the builder may tune within R1, R5 and R6, recording the choice in `decisions.md`. Say if you want either one fixed instead.
