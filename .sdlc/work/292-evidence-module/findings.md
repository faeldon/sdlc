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
> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.

Fresh review: skipped, the factory's rounds stand in

## F1. [pre-existing] [correctness] `SCRIPTS` omits `plugins/factory/scripts/run_state.py` and `autopilot.py`, so the Windows rules never check either module

tests/test_windows.py:24: `SCRIPTS` omits `plugins/factory/scripts/run_state.py` and `autopilot.py`, so the Windows rules never check either module

Evidence: tests/test_windows.py:24
Class: code review, round 1
Disposition: recorded
By: code

## F2. [nit] [correctness] `FILES` names `factory.py` and `landing.py` but not the new `plugins/factory/scripts/evidence.py`, so the code this change split out because it kept failing drops out of the function-heat indicator; add it to `FILES`

.sdlc/function-heat.py:34: `FILES` names `factory.py` and `landing.py` but not the new `plugins/factory/scripts/evidence.py`, so the code this change split out because it kept failing drops out of the function-heat indicator; add it to `FILES`

Evidence: .sdlc/function-heat.py:34
Class: code review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: code

## F3. [nit] [correctness] `MEND_MARKERS`' comment still names `READ_NOT_RUN` and `CITED_NEVER_RAN` bare, though both now live in `evidence.py`; write them as `evidence.<name>`

plugins/factory/scripts/factory.py:6672: `MEND_MARKERS`' comment still names `READ_NOT_RUN` and `CITED_NEVER_RAN` bare, though both now live in `evidence.py`; write them as `evidence.<name>`

Evidence: plugins/factory/scripts/factory.py:6672
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [pre-existing] [correctness] `SCRIPTS` lists neither `plugins/factory/scripts/run_state.py` nor `autopilot.py`, so its subprocess-encoding, `shell=True`, LF-write and one-platform-import checks never read them.

tests/test_windows.py:24: `SCRIPTS` lists neither `plugins/factory/scripts/run_state.py` nor `autopilot.py`, so its subprocess-encoding, `shell=True`, LF-write and one-platform-import checks never read them.

Evidence: tests/test_windows.py:24
Class: test review, round 1
Disposition: recorded
By: test

## F5. [nit] [correctness] the R10 test's lookbehind `(?<![\w.])` skips a qualified name, so a doc naming `evidence.command_parts()` would pass; exclude only `\w`

tests/test_modules.py:394: the R10 test's lookbehind `(?<![\w.])` skips a qualified name, so a doc naming `evidence.command_parts()` would pass; exclude only `\w`

Evidence: tests/test_modules.py:394
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [context] the new evidence paragraph says `scripts/evidence.py` is "loaded and bound the same way", but the paragraph that explains that way (`landing.py`'s, line 904) comes after it.

plugins/factory/README.md:899: the new evidence paragraph says `scripts/evidence.py` is "loaded and bound the same way", but the paragraph that explains that way (`landing.py`'s, line 904) comes after it. The autopilot paragraph above already did this. Moving both below the landing paragraph would fix it, and "beside it" there would need to read "beside `factory.py`".

Evidence: plugins/factory/README.md:899
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [context] the rewrapped bullet leaves one line well past the width of the lines around it, from "docstring.

plugins/factory/README.md:360: the rewrapped bullet leaves one line well past the width of the lines around it, from "docstring. A verdict or decision that follows prose" onwards.

Evidence: plugins/factory/README.md:360
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [nit] [context] not a doc, but the retrospective's function-hotspot list names `factory.py` and `landing.py` and not `evidence.py`.

.sdlc/function-heat.py:36: not a doc, but the retrospective's function-hotspot list names `factory.py` and `landing.py` and not `evidence.py`. The functions that moved, which this change calls the most reworked, would drop out of that indicator.

Evidence: .sdlc/function-heat.py:36
Class: docs review, round 1
Disposition: recorded
Theme: retro
Cost: S
Value: med
By: docs
