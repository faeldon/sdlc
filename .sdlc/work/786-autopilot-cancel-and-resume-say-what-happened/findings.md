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

## F1. [important] [correctness] A `--cancel` aimed at an ended run can now end a freshly begun run right away.

plugins/factory/scripts/autopilot.py:2245: A `--cancel` aimed at an ended run can now end a freshly begun run right away. `--begin` releases the lock before it unlinks the cancel file and writes the new state. A cancel whose first probe meets `--begin`'s probe writes its file, and the retry under the lock then reads the new run's state and calls `end_stopped()` on it. Fix: in the retry, only end the run whose id the cancel saw (or failed to see) at its first probe, or have `--begin` hold the lock while it writes the state. Failure scenario: The person runs `--cancel` on the old run while `--begin` is underway. `--begin`'s lock probe makes the first try fail. The cancel writes its file after `--begin`'s unlink. Within 2s it takes the lock, reads the new state (not ended) and ends the new run as cancelled before its loop starts.

Evidence: plugins/factory/scripts/autopilot.py:2245
Class: code review, round 1
Disposition: wrong
Reason: it only happens if the person cancels and begins within the same two seconds, and the run's only loss is a run they can begin again
By: code

## F2. [important] [correctness] A cancel that works can report "nothing cancelled".

plugins/factory/scripts/autopilot.py:2252: A cancel that works can report "nothing cancelled". While a loop holds the lock, `cancel_after_probe()` waits; the loop reads the file between steps or in a park slice and ends the run with reason "cancelled by autopilot --cancel". The retry then takes the lock, finds the run ended and emits `CANCEL_ENDED`. Fix: when the ended reason is the cancel's own, or the file was gone before the unlink, say the run was cancelled instead of "nothing cancelled". Failure scenario: A loop is parked waiting on a retry and reads the cancel file within the 2s window. `--cancel` then prints `nothing cancelled: run X had ended (cancelled by autopilot --cancel)`, which contradicts itself. Change 786 exists to make cancel say what happened, so this output is wrong.

Evidence: plugins/factory/scripts/autopilot.py:2252
Class: code review, round 1
Disposition: fixed
By: code

## F3. [important] [correctness] `--cancel` can answer `cancelling` when no loop holds the run.

plugins/factory/scripts/autopilot.py:2254: `--cancel` can answer `cancelling` when no loop holds the run. After `CANCEL_WAIT` (2s) it assumes the lock holder is the loop, but other holders can keep the lock longer than that: `--summary` holds it while it computes `summary()`, and another `--cancel` or `--resume` holds it through `end_stopped()`, whose `end_run()` runs `hand_back()`'s `finish` subprocesses. Fix: tell a loop's holder apart from a probe's (for example a marker the loop writes), or don't claim `cancelling` once the timeout passes. Failure scenario: Two `--cancel`s run at once on a crashed run. The first ends it through `end_stopped()`, and `hand_back()` runs `finish` for several seconds. The second gives up after 2s and prints `cancelling ... after the steps in flight` for a run no loop holds. Its cancel file, written after `end_run()` already unlinked the file, is left behind. The README's promise that it "answers `cancelling` only while a loop still holds the run" is broken.

Evidence: plugins/factory/scripts/autopilot.py:2254
Class: code review, round 1
Disposition: wrong
Reason: this needs two cancels at once or a long `--summary`, the run still ends through the other holder, and the next `--begin` clears the stray file
By: code

## F4. [important] [correctness] `--run` and `--resume` now end the run when a cancel file is present, before `still_working()` is checked.

plugins/factory/scripts/autopilot.py:2811: `--run` and `--resume` now end the run when a cancel file is present, before `still_working()` is checked. Steps of the dead loop that are still running (live busy locks) are orphaned in a run already marked ended. Their results are never applied, and `hand_back()` skips them because they are not `held`. Fix: confirm this is intended. If not, check `still_working()` first, or record those changes in the summary as still in flight. Failure scenario: A builder from the crashed loop is still building change 008 when the cancel file is present and the timer's `--resume` fires. The run ends as cancelled at once. When the builder finishes, its change sits at `stage: build`, never moved to `stage: test`, and the summary lists it as in flight with no loop left to carry it on.

Evidence: plugins/factory/scripts/autopilot.py:2811
Class: code review, round 1
Disposition: wrong
Reason: the intent's Outcome and Approach both ask for that order ("before `still_working()` is asked")
By: code

## F5. [nit] [correctness] one race gets a misleading message.

plugins/factory/scripts/autopilot.py:2246: one race gets a misleading message. A `--resume`'s probe lets go, its child `--run` takes the lock, sees the cancel file and ends the run as cancelled, and only then does `--cancel` get the lock. In that order the cancel answers `nothing cancelled: run X had ended (cancelled by autopilot --cancel)`. The cancel did take effect, so "nothing cancelled" is wrong there. The JSON (`state: ended`, `reason`) is right. Fix: when the ended reason is the cancel's own, word `said` as the run having been cancelled.

Evidence: plugins/factory/scripts/autopilot.py:2246
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F6. [nit] [correctness] `resume()` writes out `"cancelled by autopilot --cancel"`, a second copy of `end_reason()`'s cancel string.

plugins/factory/scripts/autopilot.py:2372: `resume()` writes out `"cancelled by autopilot --cancel"`, a second copy of `end_reason()`'s cancel string. Build the `said` from `end_reason({"cancel": True})`, or from a shared constant, so the two can't drift apart.

Evidence: plugins/factory/scripts/autopilot.py:2372
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F7. [nit] [correctness] the reflowed paragraph has one line far past the file's usual width.

plugins/factory/README.md:2038: the reflowed paragraph has one line far past the file's usual width. That line runs from "started without, and `said` adds…" to "`--begin` prints a `resume`…". The same goes for the line at 2184 ("…(786). A crashed run's cancel names…"). Rewrap both.

Evidence: plugins/factory/README.md:2038
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F8. [nit] [contract] the Windows breakaway fallback catches every `OSError`.

plugins/factory/scripts/autopilot.py:2340: the Windows breakaway fallback catches every `OSError`. Matching only the job refusal (`winerror` 5, access denied) would keep `alone=False` from being reported wrongly when the interpreter is missing

Evidence: plugins/factory/scripts/autopilot.py:2340
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F9. [nit] [context] plugins/factory/README.md:~2037: "A busy file no process holds stops nothing." now sits after the new Windows sentences, apart from the busy-lock sentence it belongs with.

plugins/factory/README.md:~2037: "A busy file no process holds stops nothing." now sits after the new Windows sentences, apart from the busy-lock sentence it belongs with. Move it back next to that sentence.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F10. [nit] [context] plugins/factory/README.md:~2182: the new cancel sentence runs onto one very long line, which breaks the file's wrapping.

plugins/factory/README.md:~2182: the new cancel sentence runs onto one very long line, which breaks the file's wrapping. Rewrap it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F11. [nit] [correctness] the reflowed paragraph still has a line far past the file's usual width (about 166 characters, the one starting "started without, and `said` adds…").

plugins/factory/README.md:2038: the reflowed paragraph still has a line far past the file's usual width (about 166 characters, the one starting "started without, and `said` adds…"). The same goes for the lines of about 137 and 133 characters in the other 786 additions, including the one at 2184. Rewrap them.

Evidence: plugins/factory/README.md:2038
Class: code review, round 2
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F12. [important] [context] plugins/factory/README.md:~2037: "A busy file no process holds stops nothing." now sits after the new Windows sentences, apart from the busy-lock sentence it belongs with.

plugins/factory/README.md:~2037: "A busy file no process holds stops nothing." now sits after the new Windows sentences, apart from the busy-lock sentence it belongs with. Move it back right after "...and a later tick carries on." Rewrap the line too: it now runs far past the file's wrap width.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: fixed
By: docs

## F13. [important] [context] plugins/factory/README.md:~2182-2185: the new cancel text ("with its summary; one that finds the lock taken writes the file, ...

plugins/factory/README.md:~2182-2185: the new cancel text ("with its summary; one that finds the lock taken writes the file, ... cancel names any train it left, with `/sdlc-factory:land` and `train --stop` as the ways on; `--begin` then works. `--begin` keeps a digest...") runs onto very long lines that break the file's wrapping. Rewrap it. The README should also say that when the loop reads the cancel within `CANCEL_WAIT`, `--cancel` reports the run as cancelled (`CANCEL_DONE`), not "nothing cancelled". Round 1 asked for the rewrap and the rework didn't do it, and it is still wanted.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: fixed
By: docs

## F14. [nit] [context] plugins/factory/README.md:~2037: the misplaced "A busy file..." sentence

plugins/factory/README.md:~2037: the misplaced "A busy file..." sentence

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F15. [nit] [context] plugins/factory/README.md:~2182: the over-long cancel lines

plugins/factory/README.md:~2182: the over-long cancel lines

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs
