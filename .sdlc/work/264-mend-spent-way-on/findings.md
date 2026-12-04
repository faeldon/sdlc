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

## F1. [important] [context] the list of `status` Needs-you stop texts is now incomplete.

docs/REFERENCE.md:715-717: the list of `status` Needs-you stop texts is now incomplete. The diff adds two ways to `FACTORY_STOP_NEEDS` in `scripts/sdlc.py`: `reask`, worded `stopped: rerun to ask an agent afresh`, and `hand`, worded `stopped: ship it by hand`. Add both after `stopped: rerun to ask an agent again`. Say that `again` is a mend whose reply still has to be read, and that `afresh` is the rerun whose yes starts one fresh paid session of the role. The same line says "ship it by hand or rerun" for every stop. Add that once a role's reask is used too, the only way on is `ship`.

Evidence: docs/REFERENCE.md:715-717
Class: docs review, round 1
Disposition: fixed
By: docs

## F2. [important] [context] `mending` is described only for a `mend` stop.

docs/REFERENCE.md:698-701: `mending` is described only for a `mend` stop. The diff also shows `reask`'s fresh session as `mending` (`MENDING_WAYS`, which `agent --task reask` and `--task land-reask` record as a `mend` step). Edit to "A `mend` or `reask` stop its supervisor is answering (`agent --task mend` or `--task reask` has recorded it…)". Also reword the `→ the factory is mending the <role>` line, or say it applies to either.

Evidence: docs/REFERENCE.md:698-701
Class: docs review, round 1
Disposition: fixed
By: docs

## F3. [nit] [context] {docs S low} It lists the `purpose` values for cost rows.

docs/REFERENCE.md:1501: {docs S low} It lists the `purpose` values for cost rows. I did not check whether a reask row is written as `mend` or as a new `reask`. If it is a new value, add it to this list and to the factory README's `purpose:` line at 514. If the reask is written as `mend`, that is fine.

Evidence: docs/REFERENCE.md:1501
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F4. [nit] [correctness] the added `wait for it` line runs past the file's wrapped width (about 100 columns), and so does line 722.

docs/REFERENCE.md:703: the added `wait for it` line runs past the file's wrapped width (about 100 columns), and so does line 722. Rewrap both.

Evidence: docs/REFERENCE.md:703
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [nit] [context] the reworked paragraph has a few lines past the usual wrap width, e.g.

docs/REFERENCE.md:698-702: the reworked paragraph has a few lines past the usual wrap width, e.g. "wait for it`, and stays off Needs you…".

Evidence: docs/REFERENCE.md:698-702
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [correctness] the added line runs past the file's usual wrapped width, and so does line 722.

docs/REFERENCE.md:703: the added line runs past the file's usual wrapped width, and so does line 722. Rewrap both.

Evidence: docs/REFERENCE.md:703
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F7. [nit] [correctness] `agent` computes `rnd` via `mend_round(state, role)` for every task that isn't `review`, including `land-reask`, where the `land-<n>` label overrides it.

plugins/factory/scripts/factory.py:7334: `agent` computes `rnd` via `mend_round(state, role)` for every task that isn't `review`, including `land-reask`, where the `land-<n>` label overrides it. The ternary is harder to read than it needs to be.

Evidence: plugins/factory/scripts/factory.py:7334
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F8. [nit] [correctness] the `stop` row no longer says that an agent edit to `decisions.md` or `spec.md` is the person's to fix, as the builder's land note says

plugins/factory/README.md: the `stop` row no longer says that an agent edit to `decisions.md` or `spec.md` is the person's to fix, as the builder's land note says

Evidence: plugins/factory/README.md
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F9. [nit] [context] docs/REFERENCE.md:~700: the line "wait for it`, and stays off Needs you until the agent replies or runs past its 3-hour timeout.

docs/REFERENCE.md:~700: the line "wait for it`, and stays off Needs you until the agent replies or runs past its 3-hour timeout. A factory run parked on a host resource" runs well past the wrap width after the edit. Reflow it.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F10. [nit] [context] docs/REFERENCE.md:~722: the sentence listing `status` ways on is now very long.

docs/REFERENCE.md:~722: the sentence listing `status` ways on is now very long. Splitting it into a list would be easier to read.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
