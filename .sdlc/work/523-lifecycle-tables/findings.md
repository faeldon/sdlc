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

## F1. [nit] [correctness] `cmd_ship()` refuses with a literal `_stage(path) == "dropped"`, although the table already declares which stages `ship` moves from.

scripts/sdlc.py:6283: `cmd_ship()` refuses with a literal `_stage(path) == "dropped"`, although the table already declares which stages `ship` moves from. A stage added without a `ship` row would still be stamped here. The R14 moves test would catch that, so it only matters for keeping the table as the one place the rule is written.

Evidence: scripts/sdlc.py:6283
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] `cmd_fresh()` can move the branch of a change live in a train when called directly; ask `train_refusal()` before `fresh_branch()`

plugins/factory/scripts/factory.py:10970: `cmd_fresh()` can move the branch of a change live in a train when called directly; ask `train_refusal()` before `fresh_branch()`

Evidence: plugins/factory/scripts/factory.py:10970
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F3. [nit] [correctness] the spec says every guard refuses a change with no readable `stage:`, but the guard loop (and `stage`'s refusal test at line 109) covers only declared stages; loop over `STATES` so `None` is run too, expecting a refusal

tests/test_stage_lifecycle.py:423: the spec says every guard refuses a change with no readable `stage:`, but the guard loop (and `stage`'s refusal test at line 109) covers only declared stages; loop over `STATES` so `None` is run too, expecting a refusal

Evidence: tests/test_stage_lifecycle.py:423
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F4. [nit] [correctness] for the spec's edge case of a loop that removed the train but still holds its lock, only the state is asserted; also assert that `train --begin` still refuses there

tests/test_train_lifecycle.py:95: for the spec's edge case of a loop that removed the train but still holds its lock, only the state is asserted; also assert that `train --begin` still refuses there

Evidence: tests/test_train_lifecycle.py:95
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F5. [nit] [correctness] if `tables()` found nothing, the two parametrized table tests would be skipped rather than fail; assert that `TABLES` holds the five names

tests/test_lifecycles.py:13: if `tables()` found nothing, the two parametrized table tests would be skipped rather than fail; assert that `TABLES` holds the five names

Evidence: tests/test_lifecycles.py:13
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [important] [context] it says "No state but a change's stage is stored: it is worked out on each read".

docs/PROCESS.md:109-111: it says "No state but a change's stage is stored: it is worked out on each read". The deploy record stores its state: `closing.py` writes `"state": "deploying"`, `"stopped"` or `"waiting"`, and `deploy_state()` reads that word back. Only `running` is worked out, from the lock. Edit to: "A change's stage is stored as its state, and so is a deploy's `deploying`, `stopped` or `waiting`, in the deploy record; every other state (a deploy's `running` included) is worked out on each read, from the records and locks named here."

Evidence: docs/PROCESS.md:109-111
Class: docs review, round 1
Disposition: fixed
By: docs

## F7. [important] [context] it says "Nothing but the stage is stored: the reader works the state out from the records and locks on every read, and a record never gains a field to hold it." The deploy record's `state` field holds `deploying`, `stopped` or `waiting`, and `deploy_state()` returns it.

docs/CONTRIBUTING.md:238-239: it says "Nothing but the stage is stored: the reader works the state out from the records and locks on every read, and a record never gains a field to hold it." The deploy record's `state` field holds `deploying`, `stopped` or `waiting`, and `deploy_state()` returns it. Edit to: "The stage is stored, and the deploy record already holds its `state` (`running` is that record's `deploying` with the close's lock held). Every other state is worked out from the records and locks on every read, and no record gains a field for a table."

Evidence: docs/CONTRIBUTING.md:238-239
Class: docs review, round 1
Disposition: fixed
By: docs

## F8. [important] [context] it says the tables are "the one place a state, a move or a guard is written; no guarded function holds a list of its own".

AGENTS.md:98-99: it says the tables are "the one place a state, a move or a guard is written; no guarded function holds a list of its own". Some commands still refuse by stages written inline. `sdlc.py`'s spec-marking command refuses `stage in ("shipped", "dropped")` (line 3308), and `factory.py`'s `write-spec` (line 7121) and `tell` (line 7393) compare one stage literally. An agent trusting the line would expect a table edit to move these, and it wouldn't. Edit to: "are where their states, moves and guards are declared: a guard a table names is read from it, never listed again inline (a command that takes one stage alone, as `write-spec` and `tell` do, still compares it itself): CONTRIBUTING.md, *The lifecycle tables*."

Evidence: AGENTS.md:98-99
Class: docs review, round 1
Disposition: fixed
By: docs

## F9. [nit] [context] "A guard is a key named for a step, holding the states" doesn't fit `STAGE_LIFECYCLE`'s `starts` and `holds`, which hold (tier, stage) pairs.

docs/CONTRIBUTING.md:235: "A guard is a key named for a step, holding the states" doesn't fit `STAGE_LIFECYCLE`'s `starts` and `holds`, which hold (tier, stage) pairs.

Evidence: docs/CONTRIBUTING.md:235
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F10. [nit] [contract] it says `fresh` refuses a change a train still has to land, but one offered a patch round is reported `held` with exit 0; say `fresh` never moves its branch

plugins/factory/README.md:796: it says `fresh` refuses a change a train still has to land, but one offered a patch round is reported `held` with exit 0; say `fresh` never moves its branch

Evidence: plugins/factory/README.md:796
Class: security review, round 2
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F11. [important] [context] it says that while a landing train still has the change to land, "`start --for build`, `fresh`, `patch` and `restart` all refuse, naming the train".

plugins/factory/README.md:796-798: it says that while a landing train still has the change to land, "`start --for build`, `fresh`, `patch` and `restart` all refuse, naming the train". `fresh` usually doesn't. `cmd_fresh()` returns `state: held`, exit 0, for a change that `patch_offer()` accepts (factory.py:10962-10969), and that return comes before `train_refusal()` (factory.py:10977). A live member with a READY at `stage: test`, or one at `stage: shipped` and not yet landed, takes that path, so it gets no refusal and no mention of the train. The branch stays where it is either way. Edit to: "While a landing train still has the change to land, `start --for build`, `patch` and `restart` refuse, naming the train: finish it or stop it first. `fresh` leaves its branch where it is: `held` where a patch round is on offer, and otherwise refused."

Evidence: plugins/factory/README.md:796-798
Class: docs review, round 2
Disposition: fixed
By: docs
