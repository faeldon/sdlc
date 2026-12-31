
**Open questions answered**

- *After a crash between two commands of one step, does the next loop carry on or hold?* From the code, unchanged by this change: the loop never replays a step from memory. `change_step()` starts from the place the state last recorded, and `build_step()` starts from what `verdicts` reads in the records. In a Tier 2's `spec` step, a crash before `write-spec` means the step runs again and carries on, at the cost of one more spec-writer session. A crash after it means `write-spec` refuses ("spec.md is no longer the scaffold") and the change is held. A spec is never written twice. I didn't check whether `agent --task spec` itself refuses past `stage: plan`. That held change's spec is written but its stage is still `plan`, a state only the person clears. If you want resumes to pick it up, that's a seed of its own.
- *Where does a resumed loop's output go?* To `.sdlc/reports/autopilot/<id>/loop.log` in the main checkout, which git ignores, with one stamped line per resume (R6). Why the run ended is still in `summary.md`.

**Left for you**

- *Should a loop that keeps dying be resumed without limit?* My recommendation is no limit. The dollar cap and the hours bound it, and `loop.log` shows each resume. The cost of no limit is one step's spend per tick if something kills the loop every time, until the cap is reached. A limit needs a new state key and a number only you can pick.
- **The background loop's lifetime.** A code-review fixture in `tests/fixtures/` claims the Bash tool stops a `run_in_background` command after a time limit. I didn't verify that. If it's true, Step 3's loop gets cut short, and a scheduled task then resumes it at most an hour later. Starting Step 3 detached would need `--resume`, or a new rule, in `allowed-tools`, which the intent rules out. It's your call whether that constraint should change.
- **Steps the guard doesn't see.** Only the steps in `BUSY_STEPS` hold a busy lock. A stopped loop's orphaned `accept`, `snapshot`, `stage` or `write-spec` is invisible to the guard, and so is a planner or intent-writer, which work on no change. All of these are short or touch only the run's reports. I left `accept` out of `BUSY_STEPS`, because adding it would change what the board and `status` show as busy.
- **The command after a plugin update.** The script's path in `resume.command` belongs to one installed version. After `claude plugin update`, the task either runs the old path and fails, or reaches the new code, which ends the run because the code changed. Each new run's `--begin` prints the current command, and the skill tells you to set the task again per run. Say if you'd rather have a path that doesn't depend on the version.
- **Was a crashed change opened but never recorded?** If a loop dies between `sdlc.py new` and writing the state, that change is never built by the run, as today. This change doesn't address it.

**Design notes accounted for**

- The person asked to build this anyway, against the supervisor's advice and the seed's "once a run has landed a change". Taken as decided. No requirement follows from it.
- "Use the most appropriate built-in tool": R9 and R11, with no scheduler of the plugin's own (*Alternatives rejected*).
- *Which built-in* (the supervisor's reading, a proposal). The Desktop local task was taken, as R11; the intent names it too, so there's no disagreement. `/schedule` and `/loop` are under *Alternatives rejected*. The "hourly" in R9 and the catch-up run in R11 come from that reading. The launchd/cron line was taken as one README sentence (R12).
- "`--resume` should not rely on the session living on": R5.
- *The hazard* (the supervisor's reading, not tried): confirmed in the code (`_busy()` excludes nothing, and `change_step()` never reads `busy_live()`), taken as R4. `train_running()` is not part of the guard: the loop already waits out a moving train, and a stopped loop's train steps under `--by autopilot` are refused while no loop holds the lock.
- No disagreement between the notes and the intent.

**Nits:** none were offered, so the Requirements section has no `Nits taken in:` line.

**Unread:**

- The two Claude Code docs pages the notes cite (desktop scheduled tasks and scheduled tasks). I have no web access, so R9's "hourly" and R11's catch-up and permission details rest on the notes' reading.
- The 697 change's `notes.md` and `evaluation.md` (*The timer*), which the seed points to in history. I can't read git history from here.
