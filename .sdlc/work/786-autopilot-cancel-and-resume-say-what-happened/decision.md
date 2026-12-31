DECISION: READY

**Why:** Round 3 is all `VERDICT: PASS`. The build covers every requirement in the intent. Mock-based tests cover the Windows flags and the fallback, and a `portable` test starts a real child. The two `checks.md` checks cover the skill sentences. The one thing the repo can't test is whether a loop leaves a real Windows scheduled task's job. The person already knows that gap and the intent names it as a person's step, so it doesn't stand in for a test the repo could run.

**Open items:**
- None blocking. The three unticked code findings in `notes.md` are minor and are carried below.

**Decisions to confirm:**
- No open decision or default is in `decisions.md`.

**What the person should see at the landing:**
- SHOWN: `--run` and `--resume` now end a run whose cancel file is waiting before they ask `still_working()`. Busy steps of a dead loop are then orphaned in a run already marked ended. — This is the order the intent asks for, and the finding was ruled wrong, but it is a behaviour change.
- SHOWN: The Windows breakaway fallback catches every `OSError`, not only access denied. — The security reviewer's nit (F8) was weighed low and left as built.

**A check only the person runs:**
- PERSON: Run `autopilot --resume` from a Windows scheduled task. Confirm the loop outlives the task, or that `said` warns it may end with the task. The maintainer runs it.

**For the person at ship:**
- Look first at `plugins/factory/scripts/autopilot.py`: `cancel_after_probe()`, `resume()` and `_detached()`.
- Then look at the Step 0 and allow-rule sentences in `plugins/factory/skills/autopilot/SKILL.md`.
- No published interface beyond what the intent's Affected section names is touched.

- IMPACT: patch — Cancel, resume and the Windows start behave better. No key or `state` value changes meaning.

**Undone items:**
- UNDONE: code: plugins/factory/scripts/autopilot.py:2245: A `--cancel` aimed at an ended run can now end a freshly begun run right away. `--begin` releases the lock before it unlinks the cancel file and writes the new state. A cancel whose first probe meets `--begin`'s probe writes its file, and the retry under the lock then reads the new run's state and calls `end_stopped()` on it. Fix: in the retry, only end the run whose id the cancel saw (or failed to see) at its first probe, or have `--begin` hold the lock while it writes the state. Failure scenario: The person runs `--cancel` on the old run while `--begin` is underway. `--begin`'s lock probe makes the first try fail. The cancel writes its file after `--begin`'s unlink. Within 2s it takes the lock, reads the new state (not ended) and ends the new run as cancelled before its loop starts. (minor: it only happens if the person cancels and begins within the same two seconds, and the run's only loss is a run they can begin again) → seed: A cancel must not end a run begun after the one it aimed at
- UNDONE: code: plugins/factory/scripts/autopilot.py:2254: `--cancel` can answer `cancelling` when no loop holds the run. After `CANCEL_WAIT` (2s) it assumes the lock holder is the loop, but other holders can keep the lock longer than that: `--summary` holds it while it computes `summary()`, and another `--cancel` or `--resume` holds it through `end_stopped()`, whose `end_run()` runs `hand_back()`'s `finish` subprocesses. Fix: tell a loop's holder apart from a probe's (for example a marker the loop writes), or don't claim `cancelling` once the timeout passes. Failure scenario: Two `--cancel`s run at once on a crashed run. The first ends it through `end_stopped()`, and `hand_back()` runs `finish` for several seconds. The second gives up after 2s and prints `cancelling ... after the steps in flight` for a run no loop holds. Its cancel file, written after `end_run()` already unlinked the file, is left behind. The README's promise that it "answers `cancelling` only while a loop still holds the run" is broken. (minor: this needs two cancels at once or a long `--summary`, the run still ends through the other holder, and the next `--begin` clears the stray file) → seed: `--cancel` should tell a loop's lock from a probe's before it answers `cancelling`
- UNDONE: code: plugins/factory/scripts/autopilot.py:2811: `--run` and `--resume` now end the run when a cancel file is present, before `still_working()` is checked. Steps of the dead loop that are still running (live busy locks) are orphaned in a run already marked ended. Their results are never applied, and `hand_back()` skips them because they are not `held`. Fix: confirm this is intended. If not, check `still_working()` first, or record those changes in the summary as still in flight. Failure scenario: A builder from the crashed loop is still building change 008 when the cancel file is present and the timer's `--resume` fires. The run ends as cancelled at once. When the builder finishes, its change sits at `stage: build`, never moved to `stage: test`, and the summary lists it as in flight with no loop left to carry it on. (true, but against the spec or a recorded answer: the intent's Outcome and Approach both ask for that order ("before `still_working()` is asked")) → dropped: the intent asks for this order, and F4 was ruled wrong by the arbiter
