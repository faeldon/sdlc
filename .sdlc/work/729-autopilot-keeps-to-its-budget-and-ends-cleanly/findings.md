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

## F1. [nit] [correctness] `landed_meanwhile` runs a `git log --first-parent` through `closes()` on every pass while any change is `ready`.

plugins/factory/scripts/autopilot.py:2007: `landed_meanwhile` runs a `git log --first-parent` through `closes()` on every pass while any change is `ready`. Check the base's head hash first, or cache it per pass.

Evidence: plugins/factory/scripts/autopilot.py:2007
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [pre-existing] [contract] `_run_loop()` pops `state["ended"]`, and `cmd_autopilot`'s `--run` refuses only a held lock or no state.

plugins/factory/scripts/autopilot.py:2043: `_run_loop()` pops `state["ended"]`, and `cmd_autopilot`'s `--run` refuses only a held lock or no state. So `--run` restarts a run the person ended with `--cancel`, with no new `--begin` or WAIT, and `--run` is in the skill's `allowed-tools`. 729 makes this worse: `--cancel` now ends a crashed run and leaves its train for `/sdlc-factory:land`, but a later `--run` would take that train as the run's own (`train_there()` → `resume_train()`) and land it as autopilot. Fix: `--run` refuses a state whose `ended.reason` is a cancel (or any `ended`), naming `--begin`.

Evidence: plugins/factory/scripts/autopilot.py:2043
Class: security review, round 1
Disposition: recorded
By: security

## F3. [nit] [correctness] the three parametrized mid-train cases share one body.

tests/test_autopilot.py: the three parametrized mid-train cases share one body. A failure names the case, so this is fine as is

Evidence: tests/test_autopilot.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] docs: the added clause ("and while a train runs it wakes at least every `PARK_SLICE` seconds to read them") leaves the line far longer than the paragraph's wrap.

plugins/factory/README.md:1919: docs: the added clause ("and while a train runs it wakes at least every `PARK_SLICE` seconds to read them") leaves the line far longer than the paragraph's wrap. Rewrap it.

Evidence: plugins/factory/README.md:1919
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] docs: `PARK_SLICE` is named without a pointer to where it is set.

plugins/factory/README.md:1919: docs: `PARK_SLICE` is named without a pointer to where it is set. A reader of the README can't tell its value.

Evidence: plugins/factory/README.md:1919
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
