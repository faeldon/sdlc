# 755-autopilot-resumes-after-a-crash — entries

## [2026-12-31-42] [idea] Skill Step 0 offers `--resume` for a stopped autopilot run

Left undone by 755-autopilot-resumes-after-a-crash, carried forward when it landed: The skill's Step 0 still offers only `--cancel` for a run whose loop stopped (`running: false` with no `ended`). It could also say that the person's scheduled task, or `--resume` run by hand, carries the run on. Left out because R11 covers only the lines after Step 3.
See .sdlc/work/755-autopilot-resumes-after-a-crash/notes.md in its commit.
Raised 2026-12-31.

## [2026-12-31-43] [idea] An acknowledged autopilot cancel always ends the run

Left undone by 755-autopilot-resumes-after-a-crash, carried forward when it landed: code: plugins/factory/scripts/autopilot.py:2085: A cancel can be acknowledged and then never take effect. The loop no longer clears the cancel file on start, and `--resume` and `--run` now hold the run lock briefly to probe. A `--cancel` sent during that probe sees the lock held, writes the file and answers `cancelling`. If no loop then starts (the state is `working`, or `--run` is refused STILL_WORKING), nothing ends the run. It stays open until some later loop starts, which may be never if the person deletes the timer after cancelling. Fix: when `resume()` or the `--run` refusal finds a cancel file while it holds the lock, end the run with `end_stopped()`. Or have `--cancel` wait briefly for the lock before writing the file. Failure scenario: The person runs `/sdlc-factory:autopilot` and cancels while an hourly tick holds the lock and is answering `working`. Cancel prints `cancelling after the steps in flight`. No loop runs, the state never gets `ended`, and the person deletes the scheduled task as the skill suggests. The run stays un-ended for good. (minor: the defect is real but small. The lock is held only for the milliseconds of the `still_working()` probe, and the cancel file stays until a loop runs. So the next tick, or the person's own `--run`, ends the run as cancelled. The run stays open only if that race is hit and the person also deletes the timer, and a second `--cancel` (no lock held, so `end_stopped()`) then ends it. The `--summary` lock probe already had this window before this change.)
See .sdlc/work/755-autopilot-resumes-after-a-crash/notes.md in its commit.
Raised 2026-12-31.

## [2026-12-31-44] [idea] Confirm on Windows the resumed loop outlives the task's job, else add CREATE_BREAKAWAY_FROM_JOB

Left undone by 755-autopilot-resumes-after-a-crash, carried forward when it landed: code: plugins/factory/scripts/autopilot.py:2240: On Windows the resumed loop may not outlive the scheduled task, which R5 promises it will. `_detached()` passes only `DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP`. A child started that way stays in its parent's Job object. If the task's Bash tool or Claude Desktop runs commands in a job that kills its processes on close, the loop dies when the task's session ends. Fix: also pass `CREATE_BREAKAWAY_FROM_JOB` (0x01000000), and fall back without it if breakaway is denied. Or confirm the host runs no such job. Failure scenario: On Windows, the Desktop task runs `--resume`, which answers `resumed` and exits. The task session closes its job, which ends the detached python loop within seconds. Every hourly tick repeats this, so the run never really carries on, though each tick reports `resumed`. (true, but against the spec or a recorded answer: R5 sets the Windows flags as exactly `DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP`. Nothing in the code or the spec shows that the scheduled task's host runs commands in a kill-on-close job. That would have to be confirmed on Windows before the spec's flags change.)
See .sdlc/work/755-autopilot-resumes-after-a-crash/notes.md in its commit.
Raised 2026-12-31.

## [2026-12-31-45] [nit] Log the resume line only after Popen succeeds

Left undone by 755-autopilot-resumes-after-a-crash, filed as a nit when it landed: code: plugins/factory/scripts/autopilot.py:2254: A failed start is still logged as a resume. `start_loop()` writes the 'resumed by autopilot --resume' line to `loop.log` before `Popen` runs. If `Popen` raises `OSError`, `--resume` exits 1, but the log still records a resume that never happened. Fix: write the stamped line only after `Popen` succeeds, or log the failure instead. Failure scenario: `sys.executable` no longer exists because uv's cached env was cleaned. `Popen` raises `OSError`, yet `loop.log` gains '- <stamp> resumed by autopilot --resume' with no loop output after it, which misleads whoever reads the log. (minor: true, but it only misleads someone reading the log. `--resume` still exits 1 with a `RESUME_FAILED` refusal naming the error, so the task's report shows the failure.)
See .sdlc/work/755-autopilot-resumes-after-a-crash/notes.md in its commit.

Theme: robustness
Paths: plugins/factory/scripts/autopilot.py
Cost: S
Value: low
Raised by: 755-autopilot-resumes-after-a-crash

## [2026-12-31-46] [nit] Re-read the run state inside resume()'s lock probe

Left undone by 755-autopilot-resumes-after-a-crash, filed as a nit when it landed: code: plugins/factory/scripts/autopilot.py:2276: `--resume` can say `resumed` for a run that is not resumed. `resume()` reads the state before it takes the run lock and decides from that stale copy. If the loop ends the run between that read and the lock probe, the `ended` check never fires: it writes a 'resumed' line to `loop.log`, starts a loop that is refused `ENDED_RUN`, and tells the scheduled task `resumed`. Two resumes at once both say `resumed` the same way, and the second loop is refused `UNDER_WAY`. Fix: re-read the state inside the `autopilot_lock` block. Keep the read before the lock only for the `none` answer. Failure scenario: The loop is in `end_run()` and still holds the lock while a timer tick reads the state, which has no `ended` yet. The loop releases the lock and the tick gets it. `state.get("ended")` is falsy, so the tick spawns `--run`, which refuses ENDED_RUN into the log. The task reports `resumed run <id>` for a run that has ended. (minor: this does differ from the spec's Design, which reads the state under the probe. But the child it starts is refused `ENDED_RUN` under the lock, so nothing runs; the only cost is a wrong `resumed` line and a refusal in the log. The race between two resumes is the spec's own accepted outcome ("the second child is refused `UNDER_WAY`").)
See .sdlc/work/755-autopilot-resumes-after-a-crash/notes.md in its commit.

Theme: robustness
Paths: plugins/factory/scripts/autopilot.py
Cost: S
Value: med
Raised by: 755-autopilot-resumes-after-a-crash

## [2026-12-31-47] [nit] suggest an allow rule naming `resume.command` exactly over a broad permission mode, so the unattended task's prompt is never its only boundary

Raised by the security review of 755-autopilot-resumes-after-a-crash, round 1: plugins/factory/skills/autopilot/SKILL.md:218: suggest an allow rule naming `resume.command` exactly over a broad permission mode, so the unattended task's prompt is never its only boundary

Theme: robustness
Paths: plugins/factory/skills/autopilot/SKILL.md
Cost: S
Value: med
Raised by: 755-autopilot-resumes-after-a-crash (contract)
