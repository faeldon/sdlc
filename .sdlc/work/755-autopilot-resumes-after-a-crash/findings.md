# Findings

> What a change's review found, one `## ` section a finding, committed with the change.
> `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
> heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
> ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
> words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
> `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
> line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
> `## Evidence` section: each command on a `$ ` line, then the tail of its output.

Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] A cancel can be acknowledged and then never take effect.

plugins/factory/scripts/autopilot.py:2085: A cancel can be acknowledged and then never take effect. The loop no longer clears the cancel file on start, and `--resume` and `--run` now hold the run lock briefly to probe. A `--cancel` sent during that probe sees the lock held, writes the file and answers `cancelling`. If no loop then starts (the state is `working`, or `--run` is refused STILL_WORKING), nothing ends the run. It stays open until some later loop starts, which may be never if the person deletes the timer after cancelling. Fix: when `resume()` or the `--run` refusal finds a cancel file while it holds the lock, end the run with `end_stopped()`. Or have `--cancel` wait briefly for the lock before writing the file. Failure scenario: The person runs `/sdlc-factory:autopilot` and cancels while an hourly tick holds the lock and is answering `working`. Cancel prints `cancelling after the steps in flight`. No loop runs, the state never gets `ended`, and the person deletes the scheduled task as the skill suggests. The run stays un-ended for good.

Evidence: plugins/factory/scripts/autopilot.py:2085
Class: code review, round 1
Disposition: wrong
Reason: the defect is real but small. The lock is held only for the milliseconds of the `still_working()` probe, and the cancel file stays until a loop runs. So the next tick, or the person's own `--run`, ends the run as cancelled. The run stays open only if that race is hit and the person also deletes the timer, and a second `--cancel` (no lock held, so `end_stopped()`) then ends it. The `--summary` lock probe already had this window before this change.
By: code

## F2. [important] [correctness] On Windows the resumed loop may not outlive the scheduled task, which R5 promises it will.

plugins/factory/scripts/autopilot.py:2240: On Windows the resumed loop may not outlive the scheduled task, which R5 promises it will. `_detached()` passes only `DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP`. A child started that way stays in its parent's Job object. If the task's Bash tool or Claude Desktop runs commands in a job that kills its processes on close, the loop dies when the task's session ends. Fix: also pass `CREATE_BREAKAWAY_FROM_JOB` (0x01000000), and fall back without it if breakaway is denied. Or confirm the host runs no such job. Failure scenario: On Windows, the Desktop task runs `--resume`, which answers `resumed` and exits. The task session closes its job, which ends the detached python loop within seconds. Every hourly tick repeats this, so the run never really carries on, though each tick reports `resumed`.

Evidence: plugins/factory/scripts/autopilot.py:2240
Class: code review, round 1
Disposition: wrong
Reason: R5 sets the Windows flags as exactly `DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP`. Nothing in the code or the spec shows that the scheduled task's host runs commands in a kill-on-close job. That would have to be confirmed on Windows before the spec's flags change.
By: code

## F3. [important] [correctness] A failed start is still logged as a resume.

plugins/factory/scripts/autopilot.py:2254: A failed start is still logged as a resume. `start_loop()` writes the 'resumed by autopilot --resume' line to `loop.log` before `Popen` runs. If `Popen` raises `OSError`, `--resume` exits 1, but the log still records a resume that never happened. Fix: write the stamped line only after `Popen` succeeds, or log the failure instead. Failure scenario: `sys.executable` no longer exists because uv's cached env was cleaned. `Popen` raises `OSError`, yet `loop.log` gains '- <stamp> resumed by autopilot --resume' with no loop output after it, which misleads whoever reads the log.

Evidence: plugins/factory/scripts/autopilot.py:2254
Class: code review, round 1
Disposition: wrong
Reason: true, but it only misleads someone reading the log. `--resume` still exits 1 with a `RESUME_FAILED` refusal naming the error, so the task's report shows the failure.
By: code

## F4. [important] [correctness] `--resume` can say `resumed` for a run that is not resumed.

plugins/factory/scripts/autopilot.py:2276: `--resume` can say `resumed` for a run that is not resumed. `resume()` reads the state before it takes the run lock and decides from that stale copy. If the loop ends the run between that read and the lock probe, the `ended` check never fires: it writes a 'resumed' line to `loop.log`, starts a loop that is refused `ENDED_RUN`, and tells the scheduled task `resumed`. Two resumes at once both say `resumed` the same way, and the second loop is refused `UNDER_WAY`. Fix: re-read the state inside the `autopilot_lock` block. Keep the read before the lock only for the `none` answer. Failure scenario: The loop is in `end_run()` and still holds the lock while a timer tick reads the state, which has no `ended` yet. The loop releases the lock and the tick gets it. `state.get("ended")` is falsy, so the tick spawns `--run`, which refuses ENDED_RUN into the log. The task reports `resumed run <id>` for a run that has ended.

Evidence: plugins/factory/scripts/autopilot.py:2276
Class: code review, round 1
Disposition: wrong
Reason: this does differ from the spec's Design, which reads the state under the probe. But the child it starts is refused `ENDED_RUN` under the lock, so nothing runs; the only cost is a wrong `resumed` line and a refusal in the log. The race between two resumes is the spec's own accepted outcome ("the second child is refused `UNDER_WAY`").
By: code

## F5. [nit] [correctness] `resume()` reads the state before it probes the lock and doesn't read it again once it holds the lock.

plugins/factory/scripts/autopilot.py:2276: `resume()` reads the state before it probes the lock and doesn't read it again once it holds the lock. If a loop starts and ends the run between those two moments, `--resume` reports `resumed` for a run that has already ended. The child it starts is then refused `ENDED_RUN`, and that lands in `loop.log`. That is harmless, but the `said` line is wrong. Reading the state again inside the `with` would close the gap and still keep R1's `none` answer from writing anything.

Evidence: plugins/factory/scripts/autopilot.py:2276
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F6. [nit] [correctness] `resume_hint()` puts `FACTORY_SCRIPT`'s absolute path into the command.

plugins/factory/scripts/autopilot.py:2296: `resume_hint()` puts `FACTORY_SCRIPT`'s absolute path into the command. When the plugin is installed from the marketplace, that path is a versioned cache folder. After `claude plugin update`, the run ends anyway because `code_changed()` sees the new code. But if the old folder is removed, the task's later ticks fail on a missing file instead of answering `ended`. The skill's line telling the person to delete the task once the run ends covers this in practice.

Evidence: plugins/factory/scripts/autopilot.py:2296
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F7. [nit] [correctness] the reworded *Each pass of the loop reads the off switch* paragraph now has a line well past the file's wrap width ("…resume is starting still ends the run; `--begin` removes one left from before), the clock, …").

plugins/factory/README.md:2030: the reworded *Each pass of the loop reads the off switch* paragraph now has a line well past the file's wrap width ("…resume is starting still ends the run; `--begin` removes one left from before), the clock, …"). Re-wrapping the paragraph fixes it.

Evidence: plugins/factory/README.md:2030
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F8. [nit] [contract] suggest an allow rule naming `resume.command` exactly over a broad permission mode, so the unattended task's prompt is never its only boundary

plugins/factory/skills/autopilot/SKILL.md:218: suggest an allow rule naming `resume.command` exactly over a broad permission mode, so the unattended task's prompt is never its only boundary

Evidence: plugins/factory/skills/autopilot/SKILL.md:218
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F9. [nit] [correctness] R1 asserts the `autopilot --resume --run` clash only by `SystemExit`.

tests/test_autopilot.py: R1 asserts the `autopilot --resume --run` clash only by `SystemExit`. That is enough, and the parser enforces it.

Evidence: tests/test_autopilot.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F10. [nit] [context] plugins/factory/README.md:~2030: the new "cancel" sentence runs one source line far past the wrapped width, and the line after it is also long.

plugins/factory/README.md:~2030: the new "cancel" sentence runs one source line far past the wrapped width, and the line after it is also long. Re-wrap them.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F11. [nit] [context] plugins/factory/README.md, *Resuming after a crash*: `--resume` can also exit 1 with a refusal when the loop can't be started (`RESUME_FAILED`).

plugins/factory/README.md, *Resuming after a crash*: `--resume` can also exit 1 with a refusal when the loop can't be started (`RESUME_FAILED`). The text says only "exit 0", which is true of the five states it lists. One clause would cover the failure.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
