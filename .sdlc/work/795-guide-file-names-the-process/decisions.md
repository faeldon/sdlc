# Decisions

- [x] D1 (builder round 1, default): Write R14's check as greps of the passage's lines in `AGENTS.md`, not a run of `sdlc.py readiness`? Going ahead with the greps unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: greps of the five rendered lines — the factory runs it with no one present; it proves the lines are there, and R4's test proves `readiness` reads such lines as present
  - OPTION: `uv run … sdlc.py readiness | grep` — exactly what the spec words; `uv` isn't on the read-only list, so a person has to run it at every landing
  - WHY: the read-only list refuses `uv`, and the two together prove the same outcome
  - REASON: spec
- [x] D2 (behaviour round 1, finding): The `passage` item reports `required: False`. `complete` is still false while the item is `missing` (checked in a scratch repo), so this doesn't contradict R7. → decided: seen at landing
