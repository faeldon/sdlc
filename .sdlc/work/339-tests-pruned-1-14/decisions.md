# Decisions

- [x] R1 (person, direction): leave tests/test_factory.py to 338
- [x] D1 (builder round 1, blocking): Follow R1 over R3? Your direction (decisions.md R1: leave `tests/test_factory.py` to 338) contradicts spec R3, which needs that file touched. 338 renames it to `tests/test_holding.py`. Recommend follow R1 over R3. → decided: follow R1 over R3
  - OPTION: follow R1 over R3 — no conflict with 338's rename; R3's check keeps the nine it now lists, and `test_factory.py` stays drifted until 338 lands
  - OPTION: keep R3 — I read `test_factory.py` and edit its docstring; whichever of 338 and 339 lands second rebases over a renamed file
  - WHY: 338 already moves and rewrites that file, so reading it here would be undone or conflict
