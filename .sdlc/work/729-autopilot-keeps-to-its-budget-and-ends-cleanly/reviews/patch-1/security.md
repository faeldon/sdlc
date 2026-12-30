VERDICT: PASS

## Notes

**Scope.** I reviewed only what patch round 1 changed, `git diff 6904582d…` over the five paths it touched. Both of my round-1 points are done. D3 is the `land-check` rerun when a train resumes. The second is a pre-existing point, filed in `notes.md` and raised again as D5: `--run` restarted a run that had ended.

**Trust boundaries the round touches:**
- **A resumed train's unattended landing.** It lands as `Sdlc-Landed: by=autopilot`.
- **`--run` against a state in the git common dir.** The state is a same-user file.
- **The skill's text after `--cancel`.** This is model-facing prose, and it decides nothing.

**STRIDE.** Elevation, the round-1 Medium, is closed:
- `resume_train()` now runs `land_checked()` before `train --run`, under the same rules as `land_batch()`.
- The check fails closed. A `land-check` that fails or returns nothing gives `out = {}`, so `may` is empty. Every live change is then held as "no longer lists it", and the train is stopped.
- An ended run can no longer pick up the train it left as its own. The `--run` guard refuses any state with `ended`, and the tests show this for a cancel, a crashed run and a code change.
- Tampering, spoofing and repudiation are unchanged. No new information goes out.

**What I checked:**
- **Which changes get rechecked.** `train_live()` and `member_state()` leave out `proposed` and `landed` members. So the recheck never touches a change whose pull request is open, and `train --stop` withdraws no proposal.
- **Whether train members still reach `land-check`.** `parking.ready()` still lists members at `test` or `shipped` (`STAGE_LIFECYCLE["lands"]`). Nothing in `land_signals()` or `change_entry()` excludes a change for being in a train. So the recheck is a real check, not a stop on every resume.
- **Which held changes come back.** The others go back to the queue unheld, and only through a later `land_batch()`, which runs `land-check` again.
- **Tests.** I ran `pytest -p no:randomly -n 1 tests/test_autopilot.py -k "own_train_still or resumed_train_land_check or rerun_resumes or crashed_run or code_changes_under_it"`: 7 passed. The gate record `build/patch-1.gate.md` says PASS: `./check.sh --round --remote`, Scope: round, exit 0. I didn't run the gate.

**Low findings:**
- **`--run` reads the state before it takes the lock.** `cmd_autopilot` calls `read_state()` and only then enters `autopilot_lock()`. Suppose a `--cancel` takes the lock in that gap and ends a crashed run through `end_stopped()`. Then `--run` checks its stale copy, finds no `ended`, and `_run_loop()` reads the state again and pops `ended`, undoing the cancel. It needs a `--run` and a `--cancel` at the same moment, so it is Low. Fix: read the state again inside the lock before the `ended` check.
- **A failed `train --stop` isn't read.** `resume_train()` doesn't check the stop's result. If the stop fails, the train stays and the next pass resumes it again. Each pass runs `land-check` again, so nothing lands past a hold that still applies. The case left over: a change this run already marked `held` could land later if `land-check` stops flagging it. Even then, only what `land-check` allows lands. Info.

**Done well:** The `land-check` reading is now one function, `land_checked()`, so the fresh-train and resumed-train paths can't drift apart. The `--run` refusal is the strict form, any `ended` and not only a cancel. Each guard was shown to turn its test red when broken.

- NIT: plugins/factory/scripts/autopilot.py:2067: `_run_loop()` still pops `state["ended"]`, though `--run` now refuses an ended state first. Refusing, or asserting, there instead would keep a later caller from reviving an ended run {robustness S med}
- NIT: plugins/factory/scripts/autopilot.py:2588: `--run` reads the state before `autopilot_lock()`. Reading it inside the lock closes the race between `--cancel` and `--run` described above {robustness S med}
- NIT: plugins/factory/README.md:1947: the new line runs past the file's wrap width ("…is held in `land-check`'s words. Any other, or one a `train --run` is") {style S low}
