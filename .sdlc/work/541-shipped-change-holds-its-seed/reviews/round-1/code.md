VERDICT: PASS

## Notes

The change does what the intent asks. `analyze()` returns `holding`, every change not at `stage: dropped`. `next_up()`'s three callers (`status` text, `status --json` and the board's `register()`) all pass it, and `open` keeps its meaning.

I checked each Outcome line against the code:
- **Seeds and nits:** a shipped change holds both. `holder`, `taker` and the nit claims read `holding`, and `_nit_claims()` already counted a shipped change.
- **Dropped changes:** they're left out of `holding`, so their seeds are free again.
- **`After:` seeds:** a seed that waits on a shipped change's seed reads `ready` with that change in `depends_on`, not `waiting` as the Outcome says. The builder has already recorded this as D1 (an open default) and D2, so I'm not raising it again. The default matches how an open change behaves.
- **Milestones:** `open_names` now includes shipped changes, so one listed by number reads `open` rather than `unknown`. Neither counts towards a finished milestone, so nothing shown changes.

**What's done well:** the rule lives in one list and `next_up()`'s logic didn't need to change. The tests put a real worktree change at `shipped` and at `dropped`, and check all the forms of `status`, the board's count, and that `open` still leaves the change out.

**What I ran:** the three new tests, all passed: `uv run --group dev pytest -q -n0 tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close tests/test_sdlc.py::test_a_dropped_change_frees_its_seed tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed`. I read the gate result from `build/round-1.gate.md` (PASS, `./check.sh --round`, so it ran at round scope) and didn't run the gate.

- NIT: scripts/sdlc.py:15373: `status`'s `■ Bugs` line still builds `fixing` from `a["open"]`, so a bug that a shipped, unclosed change fixes is counted as open there while Next up counts it as being built. This was already so, and the intent keeps `open`'s readers unchanged; using `a["holding"]` here would make the two agree {robustness S low}
- NIT: plugins/factory/scripts/factory.py:11916: the seed path's refusal says "already taken by open change NNN", which now also covers a shipped change waiting on its close {style S low}
