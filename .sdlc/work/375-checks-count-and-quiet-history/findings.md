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

## F1. [pre-existing] [correctness] the arbiter keeps a change when "a requirement it names really has no code or no test", with no exemption for one that only a revert could fail and that `checks.md` proves.

plugins/factory/agents/arbiter.md:56: the arbiter keeps a change when "a requirement it names really has no code or no test", with no exemption for one that only a revert could fail and that `checks.md` proves. It could still keep a "no test" finding for such a requirement. Add the same clause the code reviewer and approver now carry. The intent's title says "every factory role", but its Outcome names only those two, so I've filed this instead of sending it back.

Evidence: plugins/factory/agents/arbiter.md:56
Class: code review, round 1
Disposition: recorded
By: code

## F2. [nit] [correctness] the inserted sentence runs into "Then look for what doesn't announce itself…" without a rewrap, leaving a line far longer than the rest of the file

plugins/factory/agents/reviewer-code.md:71: the inserted sentence runs into "Then look for what doesn't announce itself…" without a rewrap, leaving a line far longer than the rest of the file

Evidence: plugins/factory/agents/reviewer-code.md:71
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [pre-existing] [correctness] the arbiter keeps a change when a requirement "really has no code or no test", with no exemption for one that a `checks.md` check proves.

plugins/factory/agents/arbiter.md:56: the arbiter keeps a change when a requirement "really has no code or no test", with no exemption for one that a `checks.md` check proves. It could still keep a request for a suite test that `guide/review.md` doesn't ask for. The intent's Outcome names only `reviewer-code.md` and `approver.md`, but its title says "every factory role".

Evidence: plugins/factory/agents/arbiter.md:56
Class: behaviour review, round 1
Disposition: recorded
By: behaviour

## F4. [important] [context] it says "every measured block adds the cores it used to `sdlc-factory-machine-history.jsonl`".

docs/REFERENCE.md:319: it says "every measured block adds the cores it used to `sdlc-factory-machine-history.jsonl`". That is no longer true: `_use_end()` now adds a row only when `wall >= HISTORY_MIN_WALL` (2.0 s). Change it to "every measured block that held 2 seconds or more adds the cores it used to". The factory README's machine-history paragraph already says this.

Evidence: docs/REFERENCE.md:319
Class: docs review, round 1
Disposition: fixed
By: docs

## F5. [nit] [context] the `reviewer-code` row could say it "reads `checks.md`, never runs it", as the `reviewer-test` and `reviewer-behaviour` rows do

plugins/factory/README.md:681: the `reviewer-code` row could say it "reads `checks.md`, never runs it", as the `reviewer-test` and `reviewer-behaviour` rows do

Evidence: plugins/factory/README.md:681
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [pre-existing] [correctness] the arbiter keeps a change when a requirement "really has no code or no test", with no exemption for one a `checks.md` check proves.

plugins/factory/agents/arbiter.md:56: the arbiter keeps a change when a requirement "really has no code or no test", with no exemption for one a `checks.md` check proves. It could still keep a request for a suite test that `guide/review.md` doesn't ask for.

Evidence: plugins/factory/agents/arbiter.md:56
Class: behaviour review, round 2
Disposition: recorded
By: behaviour
