# 786-autopilot-cancel-and-resume-say-what-happened — entries

Retire 2026-12-31-45: taken in by 786-autopilot-cancel-and-resume-say-what-happened
Retire 2026-12-31-46: taken in by 786-autopilot-cancel-and-resume-say-what-happened
Retire 2026-12-31-47: taken in by 786-autopilot-cancel-and-resume-say-what-happened

## [2026-12-31-61] [idea] A cancel must not end a run begun after the one it aimed at

Left undone by 786-autopilot-cancel-and-resume-say-what-happened, carried forward when it landed: code: plugins/factory/scripts/autopilot.py:2245: A `--cancel` aimed at an ended run can now end a freshly begun run right away. `--begin` releases the lock before it unlinks the cancel file and writes the new state. A cancel whose first probe meets `--begin`'s probe writes its file, and the retry under the lock then reads the new run's state and calls `end_stopped()` on it. Fix: in the retry, only end the run whose id the cancel saw (or failed to see) at its first probe, or have `--begin` hold the lock while it writes the state. Failure scenario: The person runs `--cancel` on the old run while `--begin` is underway. `--begin`'s lock probe makes the first try fail. The cancel writes its file after `--begin`'s unlink. Within 2s it takes the lock, reads the new state (not ended) and ends the new run as cancelled before its loop starts. (minor: it only happens if the person cancels and begins within the same two seconds, and the run's only loss is a run they can begin again)
See .sdlc/work/786-autopilot-cancel-and-resume-say-what-happened/notes.md in its commit.
Raised 2026-12-31.

## [2026-12-31-62] [idea] `--cancel` should tell a loop's lock from a probe's before it answers `cancelling`

Left undone by 786-autopilot-cancel-and-resume-say-what-happened, carried forward when it landed: code: plugins/factory/scripts/autopilot.py:2254: `--cancel` can answer `cancelling` when no loop holds the run. After `CANCEL_WAIT` (2s) it assumes the lock holder is the loop, but other holders can keep the lock longer than that: `--summary` holds it while it computes `summary()`, and another `--cancel` or `--resume` holds it through `end_stopped()`, whose `end_run()` runs `hand_back()`'s `finish` subprocesses. Fix: tell a loop's holder apart from a probe's (for example a marker the loop writes), or don't claim `cancelling` once the timeout passes. Failure scenario: Two `--cancel`s run at once on a crashed run. The first ends it through `end_stopped()`, and `hand_back()` runs `finish` for several seconds. The second gives up after 2s and prints `cancelling ... after the steps in flight` for a run no loop holds. Its cancel file, written after `end_run()` already unlinked the file, is left behind. The README's promise that it "answers `cancelling` only while a loop still holds the run" is broken. (minor: this needs two cancels at once or a long `--summary`, the run still ends through the other holder, and the next `--begin` clears the stray file)
See .sdlc/work/786-autopilot-cancel-and-resume-say-what-happened/notes.md in its commit.
Raised 2026-12-31.
