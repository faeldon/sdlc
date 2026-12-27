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

## F1. [nit] [correctness] the new tests sit in the same file as 634's put-back tests, but the intent named `plugins/factory/tests/`.

tests/test_train.py:7782: the new tests sit in the same file as 634's put-back tests, but the intent named `plugins/factory/tests/`. That matches where the existing tests live, so it is fine.

Evidence: tests/test_train.py:7782
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] once the parent walk has passed, the `target.parent.resolve().is_relative_to(tree.resolve())` check can't fail for a path from git; a short comment calling it a backstop would stop someone later "simplifying" the walk away

plugins/factory/scripts/train.py:567: once the parent walk has passed, the `target.parent.resolve().is_relative_to(tree.resolve())` check can't fail for a path from git; a short comment calling it a backstop would stop someone later "simplifying" the walk away

Evidence: plugins/factory/scripts/train.py:567
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F3. [nit] [correctness] add a case for a left path whose parent is a regular file, and one that forces an `OSError`

tests/test_train.py:7782: add a case for a left path whose parent is a regular file, and one that forces an `OSError`

Evidence: tests/test_train.py:7782
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] docs {docs S low}.

plugins/factory/README.md:370: docs {docs S low}. A line there describes what the put-back keeps. It could mention that a left path that is a directory or sits under a symlink now refuses with a named `why`. This is optional, and the bar for a doc change isn't met.

Evidence: plugins/factory/README.md:370
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
