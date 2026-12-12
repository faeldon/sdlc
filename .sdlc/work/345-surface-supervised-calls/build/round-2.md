I made both kept changes. The 46 tests in `tests/test_surface.py` and `tests/test_feature_map.py` pass, and ruff is clean. I didn't run the full suite myself; the gate runs it on this round.

- **KEPT test (R5, idle why never in `never`):** `test_an_idle_window_is_passed_over_in_the_retire_walk` now has a third repo. Its windows, oldest first, are `SKILLS`, `SKILLS`, `SKILLS`, then `SHIP_RAN`, so the newest window is the idle one. It asserts `sdlc.py:mark-spec` is named with `windows == 4`.
  - To prove the test can fail, I added `IDLE_CALLER_WHY` to `_retire()`'s `never` tuple for one run: the test failed. I then removed it again, so `never` is back to its three whys.
- **KEPT docs (REFERENCE.md:1529):** I replaced the sentence with the reviewer's wording. A command nothing called is `unused` only when one of its own callers ran in the window. That caller must record its calls: it runs in a change's sessions and its bash runs the command.

`plan.md` didn't change, and nothing new went into `notes.md`. I raised no new decisions this round, and the round-1 default about `lookup` still stands.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_surface.py tests/test_feature_map.py
$ uv run --group dev ruff check tests/test_surface.py scripts/retro.py && uv run --group dev ruff format --check tests/test_surface.py scripts/retro.py
