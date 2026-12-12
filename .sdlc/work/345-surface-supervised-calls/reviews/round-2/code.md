VERDICT: PASS

## Notes

Both kept changes are done, and the rework introduces no new Critical or Required finding.

- **KEPT test (R5):** `tests/test_surface.py` now has the third repo. Its newest window is `SHIP_RAN`, the idle one, after three `SKILLS` windows. It asserts that `sdlc.py:mark-spec` is named with `windows == 4`.
  - I read `_retire()`: adding `IDLE_CALLER_WHY` to `never` would leave `mark-spec` out of `runs`, so this assertion would fail.
  - I did not mutate the code myself. The builder reports that it did and saw the test fail.
- **KEPT docs:** `docs/REFERENCE.md` now limits the `unused` rule to the command's own callers that record their calls, in the wording asked for. That matches what `_states()` does.
- **Done well:** the new fixture has a comment saying why the idle window must be the newest, which is what stops a later edit from weakening the test.
- **Test run:** `uv run --group dev pytest -q tests/test_surface.py -k "idle_window or quotes_every"` ran in the foreground (2 passed, 34 deselected). I did not run the gate or the full suite.
- NIT: docs/REFERENCE.md:1533: the replaced sentence left a short wrapped line ("whose changes carry no") in the middle of the paragraph, so reflow it {style S low}
