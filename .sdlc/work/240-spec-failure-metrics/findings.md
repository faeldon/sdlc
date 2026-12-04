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

## F1. [nit] [correctness] `sdlc.frontmatter_list(text, "stage")` runs before the `try`.

scripts/closing.py:424: `sdlc.frontmatter_list(text, "stage")` runs before the `try`. Measuring never refuses, so a failure there would escape the ` spec=failed` handling. Move that check inside the `try`.

Evidence: scripts/closing.py:424
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `REQ_ITEM_RE` starts with `^\s*`, so an indented continuation line that begins `R2.` would count as a new requirement.

scripts/metrics.py:1790: `REQ_ITEM_RE` starts with `^\s*`, so an indented continuation line that begins `R2.` would count as a new requirement. Spec R2 says "after an optional list marker", with no leading indent. It is harmless for the specs this plugin writes.

Evidence: scripts/metrics.py:1790
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F3. [nit] [correctness] `test_spec_figures_by_group` leaves the `0` and `21+` bands unasserted; only the `1-5` and `11-20` bands are checked.

tests/test_retro.py: `test_spec_figures_by_group` leaves the `0` and `21+` bands unasserted; only the `1-5` and `11-20` bands are checked.

Evidence: tests/test_retro.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [correctness] `_tier2_shipped` rewrites the intent by string surgery, which is brittle if the intent template changes.

tests/test_archive.py: `_tier2_shipped` rewrites the intent by string surgery, which is brittle if the intent template changes.

Evidence: tests/test_archive.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [important] [context] The new clause was spliced into the middle of the `Sdlc-Rework` parenthetical list.

docs/REFERENCE.md:1755-1757: The new clause was spliced into the middle of the `Sdlc-Rework` parenthetical list. The list now reads "(the spec or plan edited after their stage, as the transcripts show it, so a spec a factory agent or a landing fixed counts none there: `Sdlc-Spec` measures that from git, `revise` answers, failed gate runs, …". The colon cuts the list off and `revise` answers now looks like part of the `Sdlc-Spec` clause. Fix: keep the list intact, as "(the spec or plan edited after their stage, `revise` answers, failed gate runs, ship reruns, lines written against lines kept, …)". After the list, add a separate sentence: "The spec edits are read from the session transcripts, so a spec that a factory agent or a landing fixed counts none there; `Sdlc-Spec` measures that from git."

Evidence: docs/REFERENCE.md:1755-1757
Class: docs review, round 1
Disposition: fixed
By: docs

## F6. [nit] [context] the line is now very long and has an odd break; rewrapping it with the edit above fixes that.

docs/REFERENCE.md:1755: the line is now very long and has an odd break; rewrapping it with the edit above fixes that.

Evidence: docs/REFERENCE.md:1755
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F7. [nit] [correctness] `REQ_ITEM_RE` starts with `^\s*`, so an indented continuation line that begins `R2.` would count as a new requirement.

scripts/metrics.py:1782: `REQ_ITEM_RE` starts with `^\s*`, so an indented continuation line that begins `R2.` would count as a new requirement. Spec R2 says "after an optional list marker", with no leading indent. It is harmless for the specs this plugin writes.

Evidence: scripts/metrics.py:1782
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F8. [nit] [context] the line is still very long, and a few short wrapped lines in the same paragraph break oddly ("Exploration you / mean to throw / away").

docs/REFERENCE.md:1755: the line is still very long, and a few short wrapped lines in the same paragraph break oddly ("Exploration you / mean to throw / away"). A rewrap would tidy it.

Evidence: docs/REFERENCE.md:1755
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
