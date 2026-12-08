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

## F1. [nit] [correctness] `accept` on a shipped change whose commit was refused records the landing step `recheck`, because `_before_commit()` only reads `stage: test`.

plugins/factory/scripts/factory.py:8539: `accept` on a shipped change whose commit was refused records the landing step `recheck`, because `_before_commit()` only reads `stage: test`. The rerun now sends the person down this path, so the board shows "acceptance" after the gate for a change not yet committed. Record `checks` when `_commit_failed()` is true as well.

Evidence: plugins/factory/scripts/factory.py:8539
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the edited paragraph leaves one line far longer than its neighbours; rewrap it.

docs/REFERENCE.md:1672: the edited paragraph leaves one line far longer than its neighbours; rewrap it.

Evidence: docs/REFERENCE.md:1672
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] `_accept_by()` labels an attempt by the env marker alone, unlike `autopilot_running()`, which also checks the lock is held; a docstring line saying the label is self-reported and only counted, never trusted for a verdict, would stop a later reader from leaning on it

plugins/factory/scripts/factory.py:8510: `_accept_by()` labels an attempt by the env marker alone, unlike `autopilot_running()`, which also checks the lock is held; a docstring line saying the label is self-reported and only counted, never trusted for a verdict, would stop a later reader from leaning on it

Evidence: plugins/factory/scripts/factory.py:8510
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [important] [context] it says `accept_stops` is the attempts a person ran, and that the train loop's and autopilot's aren't counted.

docs/REFERENCE.md:1668: it says `accept_stops` is the attempts a person ran, and that the train loop's and autopilot's aren't counted. That holds only for records written with the new `By:` lines. A loop's attempt recorded before this change has no `By:` line, so `landing_accepts()` still counts it, and a retrospective reading older landings still overcounts. Add after the `By: autopilot` clause (line 1672): "a loop's attempt recorded before its `By:` line existed can't be told from a person's, and is counted".

Evidence: docs/REFERENCE.md:1668
Class: docs review, round 1
Disposition: fixed
By: docs

## F5. [nit] [context] the edited line runs well past the wrap width of the lines around it; rewrap it, along with the edit above

docs/REFERENCE.md:1672: the edited line runs well past the wrap width of the lines around it; rewrap it, along with the edit above

Evidence: docs/REFERENCE.md:1672
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [correctness] the rewrap left the line starting "resolved conflicts (`landing`)" far longer than the lines around it; wrap it before "`depth`:" or reflow the paragraph

docs/REFERENCE.md:1674: the rewrap left the line starting "resolved conflicts (`landing`)" far longer than the lines around it; wrap it before "`depth`:" or reflow the paragraph

Evidence: docs/REFERENCE.md:1674
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test
