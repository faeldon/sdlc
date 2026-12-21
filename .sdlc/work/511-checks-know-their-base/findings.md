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

Skill evals: ran, 3 of 3; run: .sdlc/reports/cases-2026-12-21-1
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] the edited sentence now runs to about 130 columns, well past the file's usual wrap, so rewrap it.

skills/ship/SKILL.md:153: the edited sentence now runs to about 130 columns, well past the file's usual wrap, so rewrap it.

Evidence: skills/ship/SKILL.md:153
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `warnings_by_check()` matches a warning to its check by string prefix, and a check can't be told apart from another whose name continues it.

plugins/factory/scripts/landing.py:630: `warnings_by_check()` matches a warning to its check by string prefix, and a check can't be told apart from another whose name continues it. Longest-name-first matching covers this, so it is fine today. Having `acceptance()` carry the check's name in each warning's dict would make the match safe by construction.

Evidence: plugins/factory/scripts/landing.py:630
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [important] [correctness] All three checks grep multi-word phrases as one line of a prose file.

.sdlc/work/511-checks-know-their-base/checks.md: All three checks grep multi-word phrases as one line of a prose file. Examples are `'names `"$SDLC_BASE"`, quoted, and never `git merge'`, `'compares against the index instead and passes silently'`, `'command, as listed, with each line of the part'` and `'`warnings` naming it, and only then run `sdlc.py accept'`. A rewrap of `builder.md`, `REFERENCE.md` or `ship/SKILL.md` breaks the check while the text is still there. Grep short tokens instead: `SDLC_BASE` with `--quiet "$SDLC_BASE"`, `accept --base`, `variable is unset`, and `warnings` in the ship step. Or join the file's lines and squeeze its spaces before the grep.

Evidence: .sdlc/work/511-checks-know-their-base/checks.md
Class: test review, round 1
Disposition: wrong
Reason: the check isn't broken today. I ran the combined block and it exits 0, and the phrases sit on single lines. The fragility is speculative. Acceptance checks run only for this change and are never rerun by a later one. Shorter tokens would be a style preference, not a defect.
By: test

## F4. [nit] [context] the edited line is now far past the wrapping width of the lines around it.

skills/ship/SKILL.md:153: the edited line is now far past the wrapping width of the lines around it. Re-wrap it.

Evidence: skills/ship/SKILL.md:153
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the reflowed lines are short and ragged.

plugins/factory/README.md:204: the reflowed lines are short and ragged. Re-wrap them.

Evidence: plugins/factory/README.md:204
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [correctness] the edited line is far wider than its neighbours, which wrap near 100 columns.

skills/ship/SKILL.md:153: the edited line is far wider than its neighbours, which wrap near 100 columns. Re-wrap it.

Evidence: skills/ship/SKILL.md:153
Class: code review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F7. [nit] [context] the edited line is far longer than the lines around it.

skills/ship/SKILL.md:153: the edited line is far longer than the lines around it. Re-wrap it.

Evidence: skills/ship/SKILL.md:153
Class: docs review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
