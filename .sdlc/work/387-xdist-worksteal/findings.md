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

## F1. [nit] [correctness] the new sentence makes a line well past 100 characters, while the paragraph around it wraps

docs/CONTRIBUTING.md:91: the new sentence makes a line well past 100 characters, while the paragraph around it wraps

Evidence: docs/CONTRIBUTING.md:91
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [pre-existing] [correctness] `test_a_sessions_bash_timeouts_make_room_for_the_wait` (`host0` and `host2` cases) fails when the caller's `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set; it should `monkeypatch.delenv(..., raising=False)` both first.

tests/test_machine.py: `test_a_sessions_bash_timeouts_make_room_for_the_wait` (`host0` and `host2` cases) fails when the caller's `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set; it should `monkeypatch.delenv(..., raising=False)` both first.

Evidence: tests/test_machine.py
Class: test review, round 1
Disposition: recorded
By: test

## F3. [nit] [correctness] the pin checks the whole `check.sh` line, so it would also fail on a harmless flag reorder; that is acceptable and matches how the test already worked

tests/test_hand_gate.py:1272: the pin checks the whole `check.sh` line, so it would also fail on a harmless flag reorder; that is acceptable and matches how the test already worked

Evidence: tests/test_hand_gate.py:1272
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the added sentence is appended mid-paragraph, so the line now runs past the wrap width and ends "No test reads this machine's memory pressure:" on the same line.

docs/CONTRIBUTING.md:92: the added sentence is appended mid-paragraph, so the line now runs past the wrap width and ends "No test reads this machine's memory pressure:" on the same line. Rewrap it.

Evidence: docs/CONTRIBUTING.md:92
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
