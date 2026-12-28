VERDICT: PASS

All four outcomes in `intent.md` are met. There is no `spec.md`, which is normal at Tier 1.

- **Pins:** All six pins now use the v7.0.1 and v10.4.2 SHAs. The only old SHA left in the tree is a test fixture at `tests/test_ci.py:71`. It is an arbitrary pinned value for the tag/branch-refusal test, so leaving it is fine.
- **Cache pruning:** `prune-cache: true` is on all three setup-uv steps. `gate.yml` keeps `enable-cache: true` and `persist-credentials: false`.
- **Cross-file test:** `tests/test_ci.py` adds `split_pins`, and it fails when `check.yml` and `gate.yml` pin one action to different commits. `test_two_pins_of_one_action_are_refused` covers the failing case with a mixed fixture that includes a local action. `test_each_action_is_pinned_to_one_commit_across_the_workflows` runs it on the real files. `split_pins` reuses the file's `USES` and `QUOTED` regexes.
- **Fixture:** `STEP_NAMES` in `tests/test_remote_gate.py` now carries the new SHAs.
- **Gate:** `build/round-1.gate.md` is `GATE: PASS` (`./check.sh`, exit 0). I did not run any tests myself.

## Notes
- NIT: tests/test_ci.py:58: `split_pins` repeats the `uses:` parsing in `unpinned` (lines 35–40) {refactor S low}
- Done well: the cross-file rule is a pure function with its own failing-case test, so it can't pass vacuously.
