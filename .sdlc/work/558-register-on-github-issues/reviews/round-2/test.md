VERDICT: PASS

The fix is made and tested. In `scripts/register_github.py`, `_marked()` now skips any `retired` or `moved` mark whose comment's association isn't in `TRUSTED`. It records a problem instead, and both branches of `view()` go through it.

- **R4, a stranger's mark on a lower-numbered holder.** `test_a_strangers_retired_mark_steers_no_retirement` covers it. A `NONE`-association retired mark for the bug sits on the idea's lower-numbered issue #1. The first retirement run is stopped partway. The rerun closes only the bug's own issue and leaves the idea open and still labelled `sdlc:idea`. It fails without the fix, because `setdefault` would have taken #1's mark.
- **Hostile-comment matrix.** The `strangers-retired-mark` case in `test_a_hostile_comment_changes_no_neighbour` checks two things. The entries read exactly as they would without the comment. A problem naming "isn't a member" and `#3` is reported. This is a different shape from what you asked for (stopped-retirement rerun inside that test), but the dedicated test above covers the rerun path.

I ran `pytest tests/test_register_github.py -k "hostile or strangers_retired"` in the foreground with `SDLC_CPUS=2`. 8 passed, 28 deselected.

Gate record `build/round-2.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, round scope, exit 0). I didn't run the gate myself.

## Notes
- No `checks.md` sections to judge this round.
- NIT: tests/test_register_github.py:471: the stranger's mark is only tested on an open seed holder. The `not seed` branch (a retired-labelled holder from a stopped retirement) also goes through `_marked()`, but no test plants a stranger's mark there {tests S low}
