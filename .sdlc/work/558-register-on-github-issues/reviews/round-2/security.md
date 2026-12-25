VERDICT: PASS

## Notes

**The kept change from round 1 is done.** `view()` now passes every `retired` and `moved` mark through the new `_marked()` (`scripts/register_github.py:262-271`), in both places it reads them (lines 291 and 301). `_marked()` drops any mark whose comment's `association` isn't in `TRUSTED` and reports it as a `vet` problem. `association` is the comment's own `authorAssociation`, and defaults to `NONE` when GitHub gives none (`scripts/trackers/github.py:833`). That makes it fail closed. `_retire()` takes its rerun target only from `view()["retired"]`, so a stranger's mark can no longer steer a retirement onto another issue. A stranger also can't fake the retired holder's own branch: the `sdlc:retired` label needs triage permission. The module docstring now states the rule.

**What I checked and ran:**
- My round-1 probe, run again by calling `view()` directly: a `NONE` retired mark on #3 against an `OWNER` one on #7. It now gives `{'2026-12-24-5': {'issue': 7, 'comment': 901}}` and records the problem for #3's comment 900.
- `test_a_hostile_comment_changes_no_neighbour` (which now has the `strangers-retired-mark` case) and `test_a_strangers_retired_mark_steers_no_retirement`: 8 passed. The second covers the exact attack: a stranger's mark on the lower-numbered idea issue, then a stopped retirement rerun. Only the bug's own issue gets closed. The build notes say both tests were red before the fix, and went red again when the author check was disabled.
- The round-2 gate record: `GATE: PASS` with exit 0, scope round.

**Medium (correctness, not security):** this is a member's own marks, so no stranger can trigger it. `_marked()` keeps the first mark per id by issue number, and `moved` and `retired` count the same. Take a nit moved from theme holder #3 to #7 and later retired there. If that retirement stops after its first write, the rerun finds no live entry and takes #3's `moved` mark. I confirmed this with `view()`: it gives `{'issue': 3, ...}`. `_retire()` then adds #3 to `touched` instead of #7, so #7 is never tidied: its summary isn't rewritten, and it isn't closed if empty. **Fix:** let a `retired` mark replace a `moved` one in `_marked()`, e.g. store `kind` and overwrite when the stored mark is `moved` and the new one is `retired`.

**Low, still true:** `labels_of()` still builds `theme:<name>` straight from the entry, and nothing refuses a comma in a theme.

- NIT: scripts/trackers/github.py:880: `gh`'s `--label` / `--add-label` split on commas, so a `Theme:` value holding a comma becomes two labels. Refuse commas in themes in `entry_problems()` {robustness S low}

**Done well:** strangers' marks are reported rather than silently ignored, so a planted comment shows up in `vet` for the person. The second test exercises the real stopped-then-rerun path through the fake `gh`, not just `view()`, which is what the attack needed.
