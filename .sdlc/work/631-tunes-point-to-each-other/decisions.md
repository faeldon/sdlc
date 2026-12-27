# Decisions

- [x] D1 (builder round 1, default): Run `sdlc.py tune` through `factory._sdlc()` rather than with `child_env()` as the Approach says. Going ahead with `_sdlc()` unless told otherwise. → settled by the approver: how `sdlc.py tune` is run is an implementation detail, not a contract. The intent's Constraints and Contracts only require running the `sdlc_path()` one. `factory._sdlc()` does that, and the code and tests (null with a `why` on failure) cover the failure cases.
  - OPTION: `factory._sdlc()` — it is how every other factory command runs `sdlc.py`: this version is pinned, the env is `host_env()` without `UNSET_FOR_SDLC`, there is a timeout, and no shell
  - OPTION: a new `child_env()` subprocess — follows the Approach word for word, but is a second way of running `sdlc.py` to keep in step
  - WHY: AGENTS.md says the factory runs core only through the `sdlc.py` that `sdlc_path()` finds, and `_sdlc()` already does exactly that
  - REASON: spec
- [x] D2 (builder round 1, default): Leave train sizes out of the retrospective's `land.batch` evidence. Going ahead with ejections alone unless told otherwise. → settled by the approver: the intent's Constraints say the retrospective "reads only the figures its counts already carry", with no new counts. Train sizes aren't in those counts, so leaving them out follows the intent. The skill text uses ejections alone.
  - OPTION: ejections alone — the retrospective's `pipeline` counts hold `landing.ejections`, and as far as I can tell no train sizes
  - OPTION: add train sizes — `retro.py` would have to count them, which the intent rules out ("reads only the figures its counts already carry")
  - WHY: the intent's constraint that the retrospective adds no new counts
  - REASON: spec
- [x] D3 (builder round 1, finding): the remote gate warned during this check that the gate mirror's Actions budget runs out today (2026-12-27), before it resets on 2027-01-01. Raising it by about $167 would cover the gap. Until then, round gates will fall back to running on this machine. → decided: seen at landing
