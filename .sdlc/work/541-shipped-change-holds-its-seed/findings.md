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

## F1. [nit] [correctness] `status`'s `■ Bugs` line still builds `fixing` from `a["open"]`, so a bug that a shipped, unclosed change fixes is counted as open there while Next up counts it as being built.

scripts/sdlc.py:15373: `status`'s `■ Bugs` line still builds `fixing` from `a["open"]`, so a bug that a shipped, unclosed change fixes is counted as open there while Next up counts it as being built. This was already so, and the intent keeps `open`'s readers unchanged; using `a["holding"]` here would make the two agree

Evidence: scripts/sdlc.py:15373
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the seed path's refusal says "already taken by open change NNN", which now also covers a shipped change waiting on its close

plugins/factory/scripts/factory.py:11916: the seed path's refusal says "already taken by open change NNN", which now also covers a shipped change waiting on its close

Evidence: plugins/factory/scripts/factory.py:11916
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [pre-existing] [correctness] `status`'s `■ Bugs` figures still read `a["open"]` alone, so a bug whose fix has shipped but not closed is still counted as open and pointed at `/sdlc:bug`, while Next up now counts it as being built.

scripts/sdlc.py:15373: `status`'s `■ Bugs` figures still read `a["open"]` alone, so a bug whose fix has shipped but not closed is still counted as open and pointed at `/sdlc:bug`, while Next up now counts it as being built.

Evidence: scripts/sdlc.py:15373
Class: ux review, round 1
Disposition: recorded
By: ux

## F4. [important] [context] it says the board's Seeds button counts each ready idea, bug and open nit "that no open change builds".

docs/REFERENCE.md:1453-1454: it says the board's Seeds button counts each ready idea, bug and open nit "that no open change builds". A shipped change that hasn't closed now holds its seeds and nits too, and `next_up.startable` leaves them out (`board.py`'s `register()` passes `a["holding"]`). Edit it to "that no change holds, whether open or shipped and not yet closed".

Evidence: docs/REFERENCE.md:1453-1454
Class: docs review, round 1
Disposition: fixed
By: docs

## F5. [nit] [context] "taken by an open change, it can be opened" leaves out a shipped, unclosed one, which now counts the same way, with its number on `depends_on:` (D1's default)

docs/REFERENCE.md:1106: "taken by an open change, it can be opened" leaves out a shipped, unclosed one, which now counts the same way, with its number on `depends_on:` (D1's default)

Evidence: docs/REFERENCE.md:1106
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [context] `building` and `taken_by` are described as naming "the open change", but `_open_claims()` and `_nit_claims()` also name a shipped one.

docs/REFERENCE.md:1129-1130: `building` and `taken_by` are described as naming "the open change", but `_open_claims()` and `_nit_claims()` also name a shipped one. That was true before this diff, and the new sentence at 1125-1127 now sits right above it

Evidence: docs/REFERENCE.md:1129-1130
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
