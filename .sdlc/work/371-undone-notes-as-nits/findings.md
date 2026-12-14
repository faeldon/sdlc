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

## F1. [important] [correctness] `read_nit_proposal()` takes any text before the first `: ` as a path, so a `→ nit:` can be filed with a `Paths:` that matches no file.

plugins/factory/scripts/landing.py:384: `read_nit_proposal()` takes any text before the first `: ` as a path, so a `→ nit:` can be filed with a `Paths:` that matches no file. `README.md:12: Say the flag {docs S med}`, the reviewers' own `path:line:` shape, files `Paths: README.md:12`. `Stale comment: it names the old flag {docs S med}`, which has no path at all, files `Paths: Stale comment`. `README.md and docs/a.md: …` and `README.md (the intro): …` are filed as single paths too. I ran all four through `read_nit_proposal()` and `nit_unfiled()`, and each came back fileable. Such a nit is never offered by `offered_nits()` or found by `nits --touching`, and the no-path case breaks R2 and the intent's "never filed with none". Fix:

Evidence: plugins/factory/scripts/landing.py:384
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] `nits_beyond()` reads only the spec draft for a Tier 2, but `NIT_SECTIONS` also retires ids on the intent Approach's `Nits taken in:` line.

plugins/factory/scripts/factory.py:10470: `nits_beyond()` reads only the spec draft for a Tier 2, but `NIT_SECTIONS` also retires ids on the intent Approach's `Nits taken in:` line. An id put there, against build S2, is neither named in the seed's question nor checked as free; reading both sections for a Tier 2 would close it

Evidence: plugins/factory/scripts/factory.py:10470
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F3. [nit] [correctness] `offered_nits()` offers a register nit that `sdlc.py nits` reports a problem with, so one with no `Cost:` or `Value:` reaches the prompt as `(None None, …)`; skip entries whose cost or value is outside the rubric

plugins/factory/scripts/factory.py:10043: `offered_nits()` offers a register nit that `sdlc.py nits` reports a problem with, so one with no `Cost:` or `Value:` reaches the prompt as `(None None, …)`; skip entries whose cost or value is outside the rubric

Evidence: plugins/factory/scripts/factory.py:10043
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [correctness] R10 says neither `--revise` nor `--recheck` offers nits, but only `--recheck` is asserted.

tests/test_factory_decisions.py:181: R10 says neither `--revise` nor `--recheck` offers nits, but only `--recheck` is asserted. The `spec-revise` golden runs with an empty offer, so it wouldn't catch an offer added to a revision; add a `revise=` run here

Evidence: tests/test_factory_decisions.py:181
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [correctness] `raising=False` on the `offered_nits` stub looks left over from before the function existed; without it, a rename would fail at the stub

tests/test_prompts.py:112: `raising=False` on the `offered_nits` stub looks left over from before the function existed; without it, a rename would fail at the stub

Evidence: tests/test_prompts.py:112
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [important] [correctness] a `→ nit:` with no path but a colon in its title is filed as a `[nit]` with a bogus path.

plugins/factory/scripts/landing.py:382: a `→ nit:` with no path but a colon in its title is filed as a `[nit]` with a bogus path. `Tidy the log: say it once {docs S low}` reads as path `Tidy the log`, title `say it once`, and `nit_unfiled()` returns None. R2 says a `→ nit:` with no path is carried as a seed and never filed. A nit filed this way has a `Paths:` naming no file, so `offered_nits()` can't match it to the file it was meant for. Treat a "path" containing whitespace as no path, so the note is carried as a seed with its reason, and add that case to `test_a_nit_that_cant_be_filed_is_carried_as_a_seed`.

Evidence: plugins/factory/scripts/landing.py:382
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F7. [nit] [context] "the factory offers open nits to its own drafts on the same paths too" doesn't say autopilot's spec drafts are offered none (`offer_part()` returns nothing under `autopilot_running()`).

docs/REFERENCE.md:679: "the factory offers open nits to its own drafts on the same paths too" doesn't say autopilot's spec drafts are offered none (`offer_part()` returns nothing under `autopilot_running()`). Appending "(an autopilot run's spec-writer is offered none)" would make it exact.

Evidence: docs/REFERENCE.md:679
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [nit] [correctness] a one-word prefix with no path, such as `Docs: say the flag {docs S med}`, is still filed with `Paths: Docs`, which matches no file; carrying it as a seed when the path names nothing in the tree and has no `.` or `/` would close it

plugins/factory/scripts/landing.py:385: a one-word prefix with no path, such as `Docs: say the flag {docs S med}`, is still filed with `Paths: Docs`, which matches no file; carrying it as a seed when the path names nothing in the tree and has no `.` or `/` would close it

Evidence: plugins/factory/scripts/landing.py:385
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F9. [nit] [correctness] rejecting `(` and `)` also rejects real paths such as `app/(admin)/page.tsx`, so that nit is carried as a seed saying "it names no path"; the whitespace and colon tests already catch `README.md (the intro)`, so the parentheses can be dropped from the pattern

plugins/factory/scripts/landing.py:386: rejecting `(` and `)` also rejects real paths such as `app/(admin)/page.tsx`, so that nit is carried as a seed saying "it names no path"; the whitespace and colon tests already catch `README.md (the intro)`, so the parentheses can be dropped from the pattern

Evidence: plugins/factory/scripts/landing.py:386
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code
