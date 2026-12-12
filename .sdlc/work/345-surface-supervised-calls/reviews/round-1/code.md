VERDICT: PASS

## Notes

No Critical or Required findings. R1–R9 each have code and a test. R10 rests on the gate record, which is green at `Scope: round` with `./round-check.sh`, so the full `check.sh` runs at landing.

- **Requirements:**
  - The side-file site (R1) is built from `path.name` and looked up as the site first, then the skill, then `inside`.
  - The order in `measured()` matches the spec's Design: no caller, outside, unrecorded, idle caller, then unused.
  - A command with calls still reads `used`, even though `measured()` may hand back an idle why for it, because the count takes priority.
  - The key branch orders the whys as R6 says, and `_retire()`'s `never` is unchanged.
- **Open decision:** `lookup` staying on the retire list is already D1 in `decisions.md`, so I haven't raised it again.
- **Done well:** the rule reuses the `_uses()` counter and adds no list of command names. The second half of the R5 test (three windows where `/sdlc:spec` never ran) would fail without the rule. The R8 extension fails on a `SKILL_RUNS` key that names a side file that doesn't exist.
- **Commands run**, both in the foreground, all passing:
  - `uv run --group dev pytest -q tests/test_surface.py -k "batch_only or idle or recorded_caller or without_skill_lines or own_runs or says_where or quotes_every"` (9 passed)
  - `uv run --group dev pytest -q tests/test_surface.py -k "test_a_call_counts_once or retire"` (5 passed)
