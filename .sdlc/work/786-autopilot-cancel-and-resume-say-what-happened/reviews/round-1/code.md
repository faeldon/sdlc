VERDICT: PASS

## Notes

- NIT: plugins/factory/scripts/autopilot.py:2246: one race gets a misleading message. A `--resume`'s probe lets go, its child `--run` takes the lock, sees the cancel file and ends the run as cancelled, and only then does `--cancel` get the lock. In that order the cancel answers `nothing cancelled: run X had ended (cancelled by autopilot --cancel)`. The cancel did take effect, so "nothing cancelled" is wrong there. The JSON (`state: ended`, `reason`) is right. Fix: when the ended reason is the cancel's own, word `said` as the run having been cancelled. {robustness S med}
- NIT: plugins/factory/scripts/autopilot.py:2372: `resume()` writes out `"cancelled by autopilot --cancel"`, a second copy of `end_reason()`'s cancel string. Build the `said` from `end_reason({"cancel": True})`, or from a shared constant, so the two can't drift apart. {refactor S low}
- NIT: plugins/factory/README.md:2038: the reflowed paragraph has one line far past the file's usual width. That line runs from "started without, and `said` adds…" to "`--begin` prints a `resume`…". The same goes for the line at 2184 ("…(786). A crashed run's cancel names…"). Rewrap both. {style S low}

**What's done well**
- The cancel gap is closed in the right order. The file is written before the lock is tried again, so any holder that lets go is either a loop that will read the file or a lock `--cancel` then takes itself.
- After the gap closes, the follow-on race is covered by the second read under the lock in `--run`. In that race the cancel ends the run between the probe and the child start, and the child is then refused `ENDED_RUN`.
- The Windows fallback retries only when the breakaway flag was actually set. It re-raises a failure that has nothing to do with breakaway.
- The tests stand in for `_cancel_pause` instead of waiting on a real clock, as the constraint asks. The builder's evidence shows each new test failing on its assertion against a deliberate break.

**Coverage against the Outcome**
- Every line of the Outcome has code and a test that would fail without it.
- The two skill sentences are covered by the `checks.md` greps, which can only fail on a revert. I read those greps but didn't run them.
- The constraints hold. `none` still writes nothing, the WAIT and `allowed-tools` are untouched, and `end_stopped()` touches no agent, worktree or train.

**What I ran**
- I read the gate's record (`build/round-1.gate.md`, Scope: round, PASS).
- I ran the change's 10 new and changed tests by name, in the foreground on 1 core (`SDLC_CPUS=1`), all from `tests/test_autopilot.py`: `-k "momentary_holder or running_loop_is_left or ended_meanwhile or cancel_waits or again_under_the_lock or fails_is_said or breaks_away or real_child or detach_flags"`. All 10 passed.

**Not settled here**
- Whether `CREATE_BREAKAWAY_FROM_JOB` is allowed under a real Desktop scheduled task on Windows. The intent leaves that to the person, and the builder's `PERSON:` line names it.
