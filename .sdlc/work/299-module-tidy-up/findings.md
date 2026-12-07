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

## F1. [pre-existing] [contract] the module docstring still calls `_run_check()` "the only place it runs a host's command", but `open-seed`'s `_run_setup()` and `shots` run host commands too

plugins/factory/scripts/landing.py:15: the module docstring still calls `_run_check()` "the only place it runs a host's command", but `open-seed`'s `_run_setup()` and `shots` run host commands too

Evidence: plugins/factory/scripts/landing.py:15
Class: code review, round 1
Disposition: recorded
By: code

## F2. [nit] [correctness] the `retro.indicators` comment still says function heat reads "the four scripts", and `FILES` now holds eight; say "the scripts `function-heat.py` lists"

.sdlc/config.toml:60: the `retro.indicators` comment still says function heat reads "the four scripts", and `FILES` now holds eight; say "the scripts `function-heat.py` lists"

Evidence: .sdlc/config.toml:60
Class: code review, round 1
Disposition: recorded
Theme: docs
Cost: S
Value: med
By: code

## F3. [nit] [correctness] a `RESOURCE:` or `HOLDER:` made only of control characters passes the `all(out.values())` check and is then stripped to an empty string, so `status` would print "parked on , held by"; fall back to `"unknown"` as `read_busy()` does, in both copies

plugins/factory/scripts/parking.py:197: a `RESOURCE:` or `HOLDER:` made only of control characters passes the `all(out.values())` check and is then stripped to an empty string, so `status` would print "parked on , held by"; fall back to `"unknown"` as `read_busy()` does, in both copies

Evidence: plugins/factory/scripts/parking.py:197
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [pre-existing] [context] says `gate`, `gate --land --build` and `check` are the only places the factory runs a host's command, except `open-seed`'s setup.

plugins/factory/README.md:876: says `gate`, `gate --land --build` and `check` are the only places the factory runs a host's command, except `open-seed`'s setup. `shots` also runs `[ui] serve` and `[ui] shoot`, as lines 886 and 916-917 of the same file say. This change fixes that sentence in `AGENTS.md` only.

Evidence: plugins/factory/README.md:876
Class: docs review, round 1
Disposition: recorded
By: docs

## F5. [pre-existing] [context] "Every host command the factory runs (…)" lists only the check, `factory.py check` and the build, and says they run with `SDLC_CPUS`.

docs/REFERENCE.md:228: "Every host command the factory runs (…)" lists only the check, `factory.py check` and the build, and says they run with `SDLC_CPUS`. The factory also runs `worktree_setup`, `[ui] serve` and `[ui] shoot`, which `plugins/factory/README.md:918-919` says are not given it.

Evidence: docs/REFERENCE.md:228
Class: docs review, round 1
Disposition: recorded
By: docs
