VERDICT: PASS

Neither screenshot shows a patching card, so I couldn't check the patch-round look by eye. Round 2 reworked `landing.py` and two test files. None of them draws anything on the board, and both screenshots render cleanly.

## Notes

- **Screenshots read:** `round-2/ui/index-1280x800.png` and `index-390x844.png`, light theme only. Neither shows the dark theme.
- **Kept change (security):** the rework made it.
  - `_patch_item()` in `plugins/factory/scripts/landing.py` now drops untracked paths the base ignores. The signal, the `.amended` record and the staging all read that one list.
  - `test_a_put_back_changes_unreviewed_patch_is_a_signal` now asserts that `out/gate.log` is not in `HEAD` and is still in the worktree.
  - I read the code and the test but ran nothing.
- **Gate:** `build/round-2.gate.md` records PASS with `Scope: round`. I didn't see a test count in the lines I searched.
- **Done well:** the board takes its patch-round wording from `sdlc.patching_step()`, so it can't drift from what `status` says.
- **Also done well:** at 390px the column pills wrap and the cards stack with no clipping or sideways scroll in the part shown. At 1280px the Needs you cards and the workflow columns line up.
