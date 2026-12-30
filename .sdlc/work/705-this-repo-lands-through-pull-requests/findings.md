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

## F1. [important] [context] "a change reaches them when `/sdlc:close` fast-forwards `main`" is no longer true for every change here.

docs/CONTRIBUTING.md:43: "a change reaches them when `/sdlc:close` fast-forwards `main`" is no longer true for every change here. With `land = "pr"`, close proposes the change, and the clone's `main` moves only after GitHub merges the pull request and a later close run pulls it in. A change landed with `yes, land it directly` still moves `main` at close. Edit to: "…so a change reaches them when `main` in the clone holds it: `/sdlc:close` fast-forwards it for a direct landing, or pulls it once the pull request has merged (`land = "pr"`), never while it is still in its worktree."

Evidence: docs/CONTRIBUTING.md:43
Class: docs review, round 1
Disposition: fixed
By: docs

## F2. [important] [context] "as soon as `/sdlc:close` fast-forwards `main`" has the same problem.

.sdlc/SDLC.md:110: "as soon as `/sdlc:close` fast-forwards `main`" has the same problem. `.sdlc/SDLC.md` is not in the prompt's doc list, but the intent's Affected section names it. Make the same edit: "as soon as the change is on `main` in the clone (close's direct landing, or its pull after the pull request merges)".

Evidence: .sdlc/SDLC.md:110
Class: docs review, round 1
Disposition: fixed
By: docs

## F3. [nit] [context] the host-facing line "fast-forwards `main`" is generic, since a host's `land` varies.

README.md:123: the host-facing line "fast-forwards `main`" is generic, since a host's `land` varies. It may still be worth a pointer to REFERENCE.md's *Landing through a pull request*.

Evidence: README.md:123
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
