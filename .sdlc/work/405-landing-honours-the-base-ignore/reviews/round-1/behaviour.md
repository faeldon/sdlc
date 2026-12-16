VERDICT: PASS

The new test passes. It builds a base that adds a `gen/` ignore line after the change branched. It then checks that `land`, `stack` and the record's amend all go on. They leave `gen/out/big.bin` untouched and uncommitted. The same test checks that an untracked `tool.lock` or `keep.bin`, and a tracked `gen/kept.txt`, are still refused.

- FINDING: The change touches `factory.py` as well as `landing.py`. It adds `ls-tree` to `_GIT_KEPT` and `check-ignore` to `_GIT_PASSED`. The intent's Affected list doesn't name `factory.py`, but the edit is small and the new code needs it.

## Notes
- **Spec:** the change has no `spec.md` (Tier 1), so I used the intent's Outcome and Approach as the spec.
- **End-to-end path:** I ran the one test that exercises the whole path. I did not run the whole suite, since the gate record already covers it.
- **Gate:** the gate record `build/round-1.gate.md` shows `GATE: PASS` for `./check.sh`, exit 0.
- **Ignore rules:** `_base_ignored()` reads every `.gitignore` in the base's committed tree, nested ones included. It never reads the worktree's own files, so a change can't widen its own exemption.
- **Nothing is deleted:** ignored paths are only left out of the checks. `_ship_args()` passes them to `sdlc.py ship` as `--leave`, which `sdlc.py` already supports.
- **Tracked edits:** tracked files still count, because the filter applies only to `??` entries.
- **`checks.md`:** none exists for this change, so there was nothing to read.
- **Tool-call retry:** my first read-only command exited 75 because the machine's slots stayed short, so I ran it again.

## Evidence
$ uv run --group dev pytest tests/test_land.py::test_a_landing_leaves_out_what_the_base_ignores -q -n 1
