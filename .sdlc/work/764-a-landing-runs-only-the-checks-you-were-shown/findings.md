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

## F1. [nit] [contract] `checks_unshown()` hashes `checks.md` again, not the `checks_sha` the member entry recorded seconds earlier, so a file flipped back in between passes the comparison while the train clears what the entry recorded; compare `state["changes"][name]["checks_sha"]` instead

plugins/factory/scripts/train.py:1009: `checks_unshown()` hashes `checks.md` again, not the `checks_sha` the member entry recorded seconds earlier, so a file flipped back in between passes the comparison while the train clears what the entry recorded; compare `state["changes"][name]["checks_sha"]` instead

Evidence: plugins/factory/scripts/train.py:1009
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F2. [nit] [contract] `vouched()` and `read_checks_record()` each read the approver's record, so a swap between the two reads an unvouched reply; read the text once, check it with `vouched_text()` and parse that text

plugins/factory/scripts/landing.py:2811: `vouched()` and `read_checks_record()` each read the approver's record, so a swap between the two reads an unvouched reply; read the text once, check it with `vouched_text()` and parse that text

Evidence: plugins/factory/scripts/landing.py:2811
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F3. [nit] [correctness] the checks-differ test has no separate `edited` case, though it shares the added and removed path

tests/test_train_loop.py: the checks-differ test has no separate `edited` case, though it shares the added and removed path

Evidence: tests/test_train_loop.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the `sdlc-factory-land-shown.json` description ("each change's terms as last shown") could also say each entry now holds the `checks_sha()` it showed.

plugins/factory/README.md:44: the `sdlc-factory-land-shown.json` description ("each change's terms as last shown") could also say each entry now holds the `checks_sha()` it showed.

Evidence: plugins/factory/README.md:44
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the read-only list's joined `grep`/`ugrep` `-f` handling is described in no doc.

plugins/factory/README.md: the read-only list's joined `grep`/`ugrep` `-f` handling is described in no doc. The `read_only_command()` docstring covers it, which is enough.

Evidence: plugins/factory/README.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
