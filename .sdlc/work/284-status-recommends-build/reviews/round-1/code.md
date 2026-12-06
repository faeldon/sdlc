VERDICT: PASS

Nothing needs changing. The gate record `build/round-1.gate.md` is green. I ran no tests myself.

- **Correctness.** All three outcomes have code.
  - `seed_command()` returns `/sdlc-factory:build <ids>` only when the factory is on and every row has an entry id. Otherwise it returns intent's command, `/sdlc:setup` when `.sdlc/work/` is ignored, or a fix line when an `Issue:` isn't `#N`.
  - The seed row, the theme group and the nits lines all use it. Core only calls `factory_enabled()` and never runs `factory.py`.
  - The constraint about seed 2026-12-05-7 is met, since it landed as 285 (`e84eae6d`). Build now takes groups, and `worktree_setup` is named after its yes, so a group needs no special case.
  - `test_status_names_build_only_where_seed_takes_it` pins the copy against `cmd_seed()` for a single seed, groups, a bad `Issue:` and an ignored folder.
- **Contract.** `Callable` is imported in the script's existing style. `factory.py` isn't imported. `status --json`'s `command` field keeps its meaning.
- **Decisions.** D1 to D3 are open defaults. They are reasonable and I have no objection, so I'm not superseding them.

## Notes
- NIT: scripts/sdlc.py:8013: the fix line is a plain sentence in the `command` field, not a runnable command. The intent asks for this, but a consumer that executes `command` would trip on it. Worth a check of how the board shows it. {robustness S low}
- Done well: the ignored-folder case also covers the nits line, and the pin test builds a real host fixture.
- Ran: `git diff`, and read the gate record and the plan.
