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

## F1. [nit] [correctness] the new line "nothing: the landing train absorbs it.

plugins/factory/skills/build/SKILL.md:208: the new line "nothing: the landing train absorbs it. A `depends_on:` id that names a dropped change, or no change at all, is a `warnings`" runs well past the 100-column wrap used elsewhere in the file.

Evidence: plugins/factory/skills/build/SKILL.md:208
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the docstring line "first (291 R3)," breaks mid-sentence after the edit.

plugins/factory/scripts/holding.py:133: the docstring line "first (291 R3)," breaks mid-sentence after the edit.

Evidence: plugins/factory/scripts/holding.py:133
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] the intent's Outcome says autopilot opens a seed whose only waits are same-code `edits` overlaps.

tests/test_holding.py: the intent's Outcome says autopilot opens a seed whose only waits are same-code `edits` overlaps. No autopilot-level test pins it, only `hold`'s `first` being false.

Evidence: tests/test_holding.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the edit left the paragraph unevenly wrapped.

plugins/factory/skills/build/SKILL.md:208-212: the edit left the paragraph unevenly wrapped. A line is much longer than its neighbours, after "A `depends_on:` id that names a dropped change…".

Evidence: plugins/factory/skills/build/SKILL.md:208-212
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the same, one line overruns after "That answer approves the run the question names (the".

plugins/factory/README.md:53-57: the same, one line overruns after "That answer approves the run the question names (the".

Evidence: plugins/factory/README.md:53-57
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
