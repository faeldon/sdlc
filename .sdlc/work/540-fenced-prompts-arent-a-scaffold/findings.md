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

Docs review: ran

## F1. [nit] [correctness] `_scaffold_left()` still reads prompt lines inside a fence

A written spec whose fenced example quotes one of the spec template's own prompt lines word for word is still refused as `template text left` by `artifact_gaps()`, since `_scaffold_left()` matches every body line, fenced or not. The intent's case, placeholder lines of the author's own, is fixed; this is the rarer case of quoting the template itself.

Evidence: scripts/sdlc.py:1742-1749 (`_scaffold_left()` reads `_body(text).splitlines()` whole); raised by the factory's behaviour reviewer as D3 in decisions.md.
Class: one rule fixed in one reader and left in its neighbour; `is_unfilled()` and `_scaffold_left()` both judge a scaffold.
Disposition: recorded

## F2. [nit] [context] AGENTS.md states the scaffold rule without the `checks.md` exception

AGENTS.md says two or more `<` lines outside a code fence make a scaffold, which holds for every file, but leaves out that in `checks.md` a fenced prompt counts too; REFERENCE.md and the docstring say it.

Evidence: AGENTS.md:103-105; scripts/sdlc.py:1930 (`not fenced or path.name == CHECKS`); docs/REFERENCE.md:753-755.
Class: a rule summarised in two places, its exception given in one.
Disposition: minor
Reason: the sentence stays true as written, the exception is stated where a host reads the rule (REFERENCE.md, *Templates*), and adding it would cost a line in an Architecture section already at its 400-line cap.
By: ship-docs
