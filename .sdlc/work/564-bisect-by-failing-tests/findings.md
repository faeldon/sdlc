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

## F1. [nit] [correctness] `scripts/run_records.py` (around lines 1895 and 1998): `round_gate()` and the file-notes verdict read a land gate file's last attempt, which can now be a bisect.

`scripts/run_records.py` (around lines 1895 and 1998): `round_gate()` and the file-notes verdict read a land gate file's last attempt, which can now be a bisect. They are display only, so it is harmless. If you want them to match the `train.covers()` rule, skip bisect-scope attempts there too.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `plugins/factory/scripts/train.py` (`_train_gate()`): `bisecting()` runs `bisect_for()` once for the step, and `_gate_step()` runs it again.

`plugins/factory/scripts/train.py` (`_train_gate()`): `bisecting()` runs `bisect_for()` once for the step, and `_gate_step()` runs it again. This is a small duplicate of work, with the same result both times.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] drop a bisect-scope entry whose `bisects` is None as well (`g.get("bisects") is None or g["bisects"] != bound`), so an attempt with no `Bisects:` line never counts as a verdict, even when the tip has no red

plugins/factory/scripts/train.py:324: drop a bisect-scope entry whose `bisects` is None as well (`g.get("bisects") is None or g["bisects"] != bound`), so an attempt with no `Bisects:` line never counts as a verdict, even when the tip has no red

Evidence: plugins/factory/scripts/train.py:324
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [contract] mark a bisect gate's line in `runs/land-train.md` (e.g.

plugins/factory/scripts/train.py:362: mark a bisect gate's line in `runs/land-train.md` (e.g. `GATE: 2 PASS … (bisect)`, if `TRAIN_GATE_RE` is widened to match), so a person reading the record doesn't take it for a full pass

Evidence: plugins/factory/scripts/train.py:362
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F5. [nit] [context] the list of host commands the factory runs with `SDLC_CPUS` set names `check`, `round_check` and `build`, but not `bisect_check` or `land_rest`.

docs/REFERENCE.md:595: the list of host commands the factory runs with `SDLC_CPUS` set names `check`, `round_check` and `build`, but not `bisect_check` or `land_rest`. The omission predates this change for `land_rest`. Add them if the list is meant to be complete.

Evidence: docs/REFERENCE.md:595
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [context] `gate_fail` says the script gate runs `check` on each landing.

docs/REFERENCE.md:3066: `gate_fail` says the script gate runs `check` on each landing. A bisected prefix's `Scope: bisect` attempt isn't mentioned there. Whether it counts depends on how `gate_fail` reads the attempts, so I didn't verify it.

Evidence: docs/REFERENCE.md:3066
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
