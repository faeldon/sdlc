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

## F1. [nit] [correctness] `scripts/retro.py` `_tracking()`: when the configured upstream ref is missing, it falls through to `origin/<trunk>`.

`scripts/retro.py` `_tracking()`: when the configured upstream ref is missing, it falls through to `origin/<trunk>`. That is harmless, but it can read a different remote's ref than the one `fetch_host()` fetches. This is a rare case.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the new Step 7 line is one long physical line, over the 100-column wrap the surrounding prose keeps.

skills/retro/SKILL.md:567: the new Step 7 line is one long physical line, over the 100-column wrap the surrounding prose keeps. Rewrap it; the check squeezes whitespace, so it would still pass.

Evidence: skills/retro/SKILL.md:567
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [correctness] no test asserts `-c gc.auto=0`, `--no-tags` or `--no-recurse-submodules`.

tests/test_retro_hosts.py: no test asserts `-c gc.auto=0`, `--no-tags` or `--no-recurse-submodules`. Only the hook is behaviour-tested. A one-line argv assertion in the fetch test would pin them.

Evidence: tests/test_retro_hosts.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the new `hosts.read.at.local` line is one long line, unlike the hard-wrapped lines around it.

skills/retro/SKILL.md:567: the new `hosts.read.at.local` line is one long line, unlike the hard-wrapped lines around it.

Evidence: skills/retro/SKILL.md:567
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the wrapped `read.at` line runs past the column the other lines keep to.

skills/retro/SKILL.md:68: the wrapped `read.at` line runs past the column the other lines keep to.

Evidence: skills/retro/SKILL.md:68
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
