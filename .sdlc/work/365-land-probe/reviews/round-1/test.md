VERDICT: CHANGES

- CHANGE: tests/test_land.py: R6 (and R7's "or can't read") has no test at the signal level. Every unread case stops at `run_probe()` or `probe_answer()`, and no test names `the host's probe didn't read:`. If `land_signals()` added a signal only for `refused`, an unread probe would pass silently and `land --by auto` would go ahead, with every test still green. Add a parametrised test that runs `land_signals()` or `land-check` on unread answers (at least a non-zero exit and an unknown last line). It should assert a `probe` signal starting `the host's probe didn't read: ` and `clear` false, and that `_land_readiness(..., "auto")` refuses with it.
- CHANGE: tests/test_land.py: R3 and R4 can't tell the base branch's tip from the merge base. In `test_the_probe_runs_the_base_branchs_script` and `test_the_probe_gets_the_merge_base` the base never moves after the worktree is made, so the two are the same commit. Running the probe from the merge base's tree, or passing the tip as `{base}`, would pass both. After `_probed()`, commit a changed `probe.sh` on `main`, then assert the answer comes from the new script while `{base}` is still the old fork commit (and not `main`'s tip).

## Notes

- NIT: tests/test_land.py: `test_the_probe_gets_no_loop_marker` says it checks for an empty stdin, but pytest's capture already makes fd 0 the null device, so `cat` returns even without `stdin=DEVNULL`; put a pipe or file holding text on fd 0 and assert none of it reaches the probe {tests S med}
- NIT: tests/test_land.py: nothing runs a probe that prints non-UTF-8 bytes, so dropping `errors="replace"` (R11) would crash `land-check` with every test green {tests S med}
- NIT: tests/test_land.py: R7 says `--by autopilot` starts no probe either, but only `person` is tested; `probe=by != "person"` would pass {tests S med}
- NIT: tests/test_land.py: nothing interrupts `communicate()`, so the `BaseException` arm that kills the probe's group on Ctrl-C could be removed unnoticed {tests S low}

**Well covered**
- R1 and R2.
- R3's clean-up and untouched checkouts.
- R4's spaced path and missing `{checkout}`.
- R5's parsing.
- R6's timeout, including the grandchild being killed.
- R8 and R9.
- R10: the autopilot test also shows the rest of the batch still lands.
- R11's loop markers.
- R12's pinned copies.
- R13.

**Gate and runs**
- The gate record is `GATE: PASS` on `./round-check.sh`, `Scope: round`, exit 0. The last 80 lines it keeps show no pytest count, so I can't quote one for the gate.
- I ran `uv run --group dev pytest -q tests/test_land.py -k probe`: `35 passed, 195 deselected in 62.32s`.
- There is no `checks.md`, so there are no checks to judge.
- Both CHANGE items come from reading the code and tests. I didn't mutate any code to prove them, since this review is read-only.
