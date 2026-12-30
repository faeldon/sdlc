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

## F1. [nit] [correctness] `moved_paths()` and `_undo_lines()` each call `_tree_moves()` on the same trees, so `git diff-tree` runs twice per move.

plugins/factory/scripts/factory.py:6580: `moved_paths()` and `_undo_lines()` each call `_tree_moves()` on the same trees, so `git diff-tree` runs twice per move. Passing the first result through would save the second call.

Evidence: plugins/factory/scripts/factory.py:6580
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `finished_marked()` reads the mark for every round of every `verdicts` call and doesn't skip a round that is already `complete`, though the `or` short-circuits it.

plugins/factory/scripts/factory.py:3358: `finished_marked()` reads the mark for every round of every `verdicts` call and doesn't skip a round that is already `complete`, though the `or` short-circuits it. It also does nothing for a round whose number collides with another kind, but I found no such collision.

Evidence: plugins/factory/scripts/factory.py:3358
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [context] the `runs/moved.<session>.md` entry is one long run-on sentence.

plugins/factory/README.md:1569: the `runs/moved.<session>.md` entry is one long run-on sentence. Splitting it into a short per-line key would be easier to read.

Evidence: plugins/factory/README.md:1569
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [correctness] `finished_marked()` reads the mark for every round of every `verdicts` call and doesn't skip a round that is already `complete`.

plugins/factory/scripts/factory.py:3358: `finished_marked()` reads the mark for every round of every `verdicts` call and doesn't skip a round that is already `complete`.

Evidence: plugins/factory/scripts/factory.py:3358
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F5. [nit] [context] plugins/factory/README.md:~1588: the `runs/moved.<session>.md` entry is one very long sentence, so a short key per line kind would read more easily.

plugins/factory/README.md:~1588: the `runs/moved.<session>.md` entry is one very long sentence, so a short key per line kind would read more easily.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
