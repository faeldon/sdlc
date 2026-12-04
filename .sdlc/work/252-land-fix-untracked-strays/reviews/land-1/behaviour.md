VERDICT: PASS

The end-to-end path the intent describes is `land-fix --ask` followed by `land-fix --commit`. The tests drive both through the real `cmd_land_fix`, and all pass.

## Notes
- **Stray file:** an untracked file that was there before `--ask` is refused, and the refusal names it. The refusal also carries the `FIX_STRAYS` line telling the person to remove it or `git add` it. `HEAD` is unchanged, so nothing is amended.
- **Builder's new file:** a file the builder wrote during the round is amended in. The commit ends clean, with one commit on the branch.
- **No list:** if `build/land-<k>.untracked` is missing, every untracked path outside the change's folder is refused.
- **Rerun of `--ask`:** the list is written only when missing, so a rerun after the builder has run doesn't turn its files into strays.
- **Gate record:** `round-1.gate.md` says `GATE: PASS`, `Exit: 0` for `./check.sh`. I cited it and did not rerun the gate.
- **`checks.md`:** the change has none, so I read none and ran none.

## Evidence
$ cat .sdlc/work/252-land-fix-untracked-strays/build/round-1.gate.md
$ git diff --stat 2bb9ea7d15bd3cadd4aca4a7f0336fcf80e6f15f...HEAD
$ git diff 2bb9ea7d15bd3cadd4aca4a7f0336fcf80e6f15f...HEAD -- plugins/factory/scripts/landing.py tests/test_land.py
$ uv run --group dev pytest tests/test_land.py -q -k "fix" -p no:cacheprovider
