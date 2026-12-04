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

Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [contract] the signals list says autopilot "never lands" a change with a person's step, but nothing says the step's text is model-written and should be read before it is run by hand.

plugins/factory/skills/land/SKILL.md:121: the signals list says autopilot "never lands" a change with a person's step, but nothing says the step's text is model-written and should be read before it is run by hand. Add "(the builder's words; read before running)"

Evidence: plugins/factory/skills/land/SKILL.md:121
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F2. [nit] [correctness] `test_person_steps_read_the_run_s_builder_reports` covers the restart cutoff but not the upgrade round (`read_upgrade()`), which R2 also names.

tests/test_factory_loop.py: `test_person_steps_read_the_run_s_builder_reports` covers the restart cutoff but not the upgrade round (`read_upgrade()`), which R2 also names. Add a case with `round-N.upgraded.md`

Evidence: tests/test_factory_loop.py
Class: test review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: test

## F3. [nit] [correctness] no case shows that a person's step alone never adds the `untestable` or `next-step` part, which R6 states.

tests/test_prompts.py: no case shows that a person's step alone never adds the `untestable` or `next-step` part, which R6 states. The `approve-person` golden implies it, but a direct assertion would say it plainly

Evidence: tests/test_prompts.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] AGENTS.md (Factory paragraph, autopilot's holds): `hold_causes()` is listed as covering guards, own code and `CONTRACT`/`RELAX` lines, and now a person's step is a hold too, in `land_batch`.

AGENTS.md (Factory paragraph, autopilot's holds): `hold_causes()` is listed as covering guards, own code and `CONTRACT`/`RELAX` lines, and now a person's step is a hold too, in `land_batch`. A clause there would keep the list complete.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
