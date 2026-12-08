# Decisions

- [x] D1 (builder round 1, default): Re-record `.sdlc/setup.json` for the two new `cases.*` keys, though the spec said no `sdlc.py record` was needed? Going ahead with the re-record. → decided: the assumed default, confirmed when landing
  - OPTION: re-record — the gate's drift check (`test_this_repos_setup_record_is_current`) passes; `setup.json` gains two key names
  - OPTION: leave it — matches the spec's wording; the gate stays red on `cases.scope (new)` and `cases.run (new)`
  - WHY: AGENTS.md requires `sdlc.py drift` to report nothing, and `drift` counts config keys, not just `defaults/`
