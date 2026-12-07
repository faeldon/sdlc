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

## F1. [nit] [correctness] the edited `versions` bullet has a line over the wrap width ("Never a host's name or path." sits on the same line as the end of the `surface` text).

skills/retro/SKILL.md:70: the edited `versions` bullet has a line over the wrap width ("Never a host's name or path." sits on the same line as the end of the `surface` text). The same applies to skills/publish/SKILL.md:47 ("is landed work, pushed alone. With no"). Re-wrap both.

Evidence: skills/retro/SKILL.md:70
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [context] the new sentence wraps unevenly, with a long line before the `With no` break.

skills/publish/SKILL.md:46-49: the new sentence wraps unevenly, with a long line before the `With no` break. `{docs S low}`

Evidence: skills/publish/SKILL.md:46-49
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F3. [nit] [context] the last line of the hosts bullet runs past the wrap width.

skills/retro/SKILL.md:70-72: the last line of the hosts bullet runs past the wrap width. `{docs S low}`

Evidence: skills/retro/SKILL.md:70-72
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
