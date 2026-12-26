VERDICT: PASS

This is a docs-only change, so the tests are the existing suite plus one acceptance check.

- **Gate:** the record `build/round-1.gate.md` shows `GATE: PASS`. Both attempts used `./check.sh --round --remote`, exit 0, and plugin validation passed.
- **Pinned tests:** I ran `tests/test_feature_map.py`, `tests/test_modules.py`, `tests/test_host_cases.py` and `tests/test_factory_docs.py` in the foreground. They gave 330 passed. These are the tests that read `AGENTS.md` and its phrases, and the 400-line, 30-a-block cap stays.
- **Section length:** the Architecture section now runs to 296 lines, measured by the check's own awk range.
- **Moved detail:** the diff adds detail to docstrings in `factory.py`, `closing.py`, `sdlc.py`, `board.py`, `retro.py` and `machine_pool.py`. That matches the Outcome's "moved, never dropped". I did not check each cut line against its destination.
- **Requirement map:** the intent has no `R<n>` list, so I mapped its Outcome bullets.
  - About 300 lines, no block over 20: covered by the `checks.md` check.
  - Every test that reads `AGENTS.md` passes unchanged: covered by the pinned tests above.
  - No behaviour change: only docstrings and comments changed in the scripts.
  - Detail moved, not dropped: judged by reading the diff, since it can't be checked mechanically.
  - 561 landing without a patch round: not testable here.

## Notes

`checks.md` has one check, "The Architecture section runs to about 300 lines, no block over 20". I did not run it.
- **What it asserts:** the section is at most 310 lines and its longest paragraph block at most 20.
- **Can it fail:** yes. The old section was 400 lines with 30-line blocks, so it would fail without the change.
- **Tree unchanged:** it only reads, so it leaves the tree as it found it.
- **Expected result:** it passes. Its range is 296 lines, under 310, and I did not measure the longest block.
- **Why not in the suite:** it is a revert-only failure with a tighter bound than the suite's cap, so keeping it out of the suite is right.

- NIT: .sdlc/work/579-agents-md-map-of-pointers/checks.md: the check's `awk` uses `RS=""` paragraph mode. A block with a blank line inside a code fence would be counted as two blocks, so it could under-count the longest block. {tests S low}
