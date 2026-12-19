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

## F1. [nit] [correctness] `drop_agent_park()` reads `ROLE:` by scanning the lines itself.

`plugins/factory/scripts/parking.py:331`: `drop_agent_park()` reads `ROLE:` by scanning the lines itself. `read_park()` could return the role instead, but the plan keeps core's pinned copy untouched, so the cost outweighs the gain.

Evidence: plugins/factory/scripts/parking.py:331
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] a park file holds one `ROLE:`.

`plugins/factory/scripts/parking.py:297`: a park file holds one `ROLE:`. If a second reviewer parks while the first's park stands, the role is overwritten. The effect is that the first reviewer's later session removes the park (in effect, a sibling reviewer's park is dropped early and counted again later). This is harmless, since the park is only an understatement of the wait, but it is worth knowing about.

Evidence: plugins/factory/scripts/parking.py:297
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] `drop_agent_park()` reads `ROLE:` by scanning the lines itself, outside `read_park()`.

plugins/factory/scripts/parking.py:328: `drop_agent_park()` reads `ROLE:` by scanning the lines itself, outside `read_park()`. If `read_park()` returned `role`, the park would be parsed in one place only

Evidence: plugins/factory/scripts/parking.py:328
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [correctness] the test calls `factory.parking._agent_busy` directly to simulate the sibling's park instead of running a second `agent` call.

tests/test_factory_park.py:790: the test calls `factory.parking._agent_busy` directly to simulate the sibling's park instead of running a second `agent` call. It's reasonable for the timing, but a comment says why it can't be a real call.

Evidence: tests/test_factory_park.py:790
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [context] it describes the agent park but not the reviewer's role.

`plugins/factory/README.md:557`: it describes the agent park but not the reviewer's role. It isn't in my docs list, and the docstring covers it.

Evidence: plugins/factory/README.md:557
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
