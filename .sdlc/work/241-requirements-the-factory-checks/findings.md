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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-04-2
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] the sentence "If one of those four is missing, send it back once, to the same spec-writer, which keeps its draft in context, and" now runs well past the file's wrap width after the added item; rewrap it

plugins/factory/skills/build/SKILL.md:187: the sentence "If one of those four is missing, send it back once, to the same spec-writer, which keeps its draft in context, and" now runs well past the file's wrap width after the added item; rewrap it

Evidence: plugins/factory/skills/build/SKILL.md:187
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `requirement_items` and `move_spec` find `## Requirements` and `## Verification` by line match without tracking code fences.

plugins/factory/scripts/factory.py:2013: `requirement_items` and `move_spec` find `## Requirements` and `## Verification` by line match without tracking code fences. A fenced `## ` line inside a section would end it early. That is unlikely in a spec, but a one-line comment saying so would help

Evidence: plugins/factory/scripts/factory.py:2013
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [pre-existing] [contract] the run never checks the builder's own edits under `.sdlc/work/` (`decisions.md`, `spec.md`), so a builder could write a person's `→ decided:` answer itself.

plugins/factory/scripts/factory.py:1107: the run never checks the builder's own edits under `.sdlc/work/` (`decisions.md`, `spec.md`), so a builder could write a person's `→ decided:` answer itself. Snapshotting the hashes of `decisions.md` and `spec.md` before each agent run, and treating an agent's change to either as a stop, would close it.

Evidence: plugins/factory/scripts/factory.py:1107
Class: security review, round 1
Disposition: recorded
By: security

## F4. [nit] [contract] `requirement_items()`'s docstring says an item ends at a heading, but the loop stops only at a blank line or a new item, so a `#` line with no blank line before it is read as part of the item

plugins/factory/scripts/factory.py:1986: `requirement_items()`'s docstring says an item ends at a heading, but the loop stops only at a blank line or a new item, so a `#` line with no blank line before it is read as part of the item

Evidence: plugins/factory/scripts/factory.py:1986
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F5. [nit] [correctness] R7's `write no$` pins a line wrap, so any reflow of the paragraph fails the check; match `no \`- UNTESTABLE:\`` across lines or drop that grep

.sdlc/work/241-requirements-the-factory-checks/checks.md: R7's `write no$` pins a line wrap, so any reflow of the paragraph fails the check; match `no \`- UNTESTABLE:\`` across lines or drop that grep

Evidence: .sdlc/work/241-requirements-the-factory-checks/checks.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [context] the change-folder tree lists `- STUCK:` and `- UNTESTABLE:` lines but not that `decisions.md` can now carry a `move` answer.

plugins/factory/README.md:464: the change-folder tree lists `- STUCK:` and `- UNTESTABLE:` lines but not that `decisions.md` can now carry a `move` answer. `decisions.md` is already described elsewhere, so this is optional.

Evidence: plugins/factory/README.md:464
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
