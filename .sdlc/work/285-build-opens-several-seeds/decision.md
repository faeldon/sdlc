DECISION: READY

**Why:** Round 2 is all `VERDICT: PASS`, and the round-1 Important findings are fixed. They were the `main()` crash on a list of ids, now covered by a CLI test, and two docs edits. The gate record `round-2.gate.md` reads PASS. Only minor nits remain, and the factory filed them as minor. The spec's *Contracts touched* section names the one policy move, that `open-seed` runs `worktree_setup` after build's yes. The build matches it.

**Open items**
- None unresolved. F1/F7 and F2/F8 (code, nit) and F6 (docs, nit) are filed as `minor`.

**Decisions to confirm**
- CONFIRM: D1: The build reads `worktree_setup` from the base branch's committed config, not the working tree's `sdlc.py config`. R6 said "current", but the spec also requires `test_open_seed_refuses_a_seed_taken_since_shown`'s `ran == ["status"]` to pass unchanged. Reading the base branch also stops a change from setting its own command, as the factory's other host commands do. The only cost is that an uncommitted config edit isn't seen, and the landing's question shows the command, so the person's yes is enough.

**For the person at ship**
- Look first at `plugins/factory/scripts/factory.py`: `cmd_seed()`, `cmd_open_seed()`, `_run_setup()` and the `main()` guard. Then at the new `taken_by` in `scripts/sdlc.py`'s `_nits_report()`, and the AGENTS.md factory paragraph.
- Published interface already approved: the factory runs a host command in a third place, `open-seed`'s `_run_setup()`. The approved spec's *Contracts touched* names it, and R14 rewrites the AGENTS.md paragraph.
- The additive `taken_by` key on `sdlc.py nits` is covered by R3 of the spec.
- The two maintainer checks the builder named are treated as done at the landing: `/sdlc-factory:build <idea> <idea>` for a Tier 2 in a scratch host whose `worktree_setup` writes a marker, and `<nit> <nit>` for a Tier 1. Check the question, that the marker is written once, and the intent's lines. Neither stands in for a test the repo could run. R1–R13 each have a test, the CLI path is tested through `main()`, and the gate is green.

- IMPACT: minor — someone holding the previous release can now open several seeds as one change with `/sdlc-factory:build`, and a repo that sets `commands.worktree_setup` can now use the seed path. `sdlc.py nits` also gains a `taken_by` key.

**Undone items:** `notes.md` doesn't exist, so there are none.
