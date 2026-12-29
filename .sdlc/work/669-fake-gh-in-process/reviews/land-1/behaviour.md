VERDICT: PASS

No CHANGE items. The spec names no end-to-end command, so I ran the closest path: the change's own tests for the in-process fake `gh`, on the rebased tree.

## Notes

- **`## No test renamed, merged or deleted`:** I expect it to pass. Against the rebase point, no test name from the base's `tests/test_*.py` files is missing. The count of removed parametrize, `pytest.param` and `ids=` lines is 0.
- **`## CONTRIBUTING says where the fake answers`:** I expect it to pass. `docs/CONTRIBUTING.md` holds `Tracker._gh`, `real_gh` and `REAL_GH_TESTS`, once each.
- **`## tests/remote_gate.py is unchanged`:** I expect it to pass. `git diff --quiet` on that file exited 0.
- **Landing resolution:** `build/land-1.md` says only the `pyproject.toml` `markers` list conflicted. The resolution keeps both `real_processes` (the reworded line) and `real_gh`. It was not retested beyond the gate and the run below.
- **Gate:** I did not rerun it. `build/land-1.gate.md` records `GATE: PASS` for `./check.sh --remote`, with exit 0.
- **Not run:** the spawn-profiler re-measure (the intent's last Outcome bullet). It is a figure a person checks.

## Evidence

I ran the three `checks.md` commands' logic by hand. The rebase point is `f8b6c30`, which is also the merge-base. Each result is in the notes above. I then ran `tests/test_fake_gh.py` at one worker (`SDLC_CPUS=1`), and all 11 tests passed. They cover the two transports answering alike, no `gh` process started, a fault in the fake being an exit, hang knobs naming the marker, the stand-in's undo, the `real_gh` set pinned by name, and `readiness()` going through `_gh`. I did not run the whole suite.
