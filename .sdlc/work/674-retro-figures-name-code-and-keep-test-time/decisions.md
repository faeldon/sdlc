# Decisions

- [x] D1 (builder round 1, default): Run the suite record's build on `SDLC_CPUS` workers when set, else `-n auto`, as the impact map's build does? Going ahead with that unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: `SDLC_CPUS` or `auto` — matches `tests/impact_map.py` and keeps a build inside a session's share; a plain shell still gets every core
  - OPTION: always `-n auto` — exactly the spec's words; a build started inside a factory session would take every core
  - WHY: the spec's Design says the build follows `tests/impact_map.py`, and that is what it does
