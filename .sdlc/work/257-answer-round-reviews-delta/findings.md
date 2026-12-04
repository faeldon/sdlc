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

## F1. [nit] [correctness] `{r["round"] for r in rounds} | {build_round(folder)} - {0}` parses as `A | (B - {0})`.

plugins/factory/scripts/factory.py:1812: `{r["round"] for r in rounds} | {build_round(folder)} - {0}` parses as `A | (B - {0})`. It works only because round 0 never exists in `rounds`. Parenthesising it would show the intent.

Evidence: plugins/factory/scripts/factory.py:1812
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [important] [correctness] R3's `ui`/`ux` rule has no test.

tests/test_factory_loop.py: R3's `ui`/`ux` rule has no test. Nothing makes a narrowed round's list hold `ui` and `ux` when the run's `[ui]` joins and the delta matches `[ui] paths`, or leave them out when it doesn't. Dropping that branch from `answer_round()` would leave the suite green. Add one answered round in a run with `[ui]` set, with one delta on a `[ui] paths` file (`missing` holds `ui` and `ux`) and one off it (neither).

Evidence: tests/test_factory_loop.py
Class: test review, round 1
Disposition: fixed
By: test

## F3. [important] [correctness] R4's "round N-1 … is before the run's `first`, or isn't `complete`" is covered only through `_unsettled`, which is an uncomplete round N-1.

tests/test_factory_loop.py: R4's "round N-1 … is before the run's `first`, or isn't `complete`" is covered only through `_unsettled`, which is an uncomplete round N-1. Nothing tests a round N-1 before `first` (for example, a restart's earlier round). Add a case, or fold it into the parametrized test.

Evidence: tests/test_factory_loop.py
Class: test review, round 1
Disposition: fixed
By: test

## F4. [nit] [correctness] R2's "record not vouched" append case is untested.

tests/test_factory_agent.py:1228: R2's "record not vouched" append case is untested. `test_a_decided_append_to_other_work_records_nothing` covers a stale hash and a round with no record, but not a record whose ledger line is missing before the append.

Evidence: tests/test_factory_agent.py:1228
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F5. [nit] [correctness] `test_a_restart_round_reviews_in_full` passes because the restart round never gets a record, so it never reaches the narrowing rule.

tests/test_factory_loop.py:1922: `test_a_restart_round_reviews_in_full` passes because the restart round never gets a record, so it never reaches the narrowing rule. It doesn't show a restart round with a forged or stale record staying full.

Evidence: tests/test_factory_loop.py:1922
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F6. [nit] [context] the new bullet is long and carries a lot of detail (the full list of conditions that bring back the whole reviewer list).

plugins/factory/README.md:251: the new bullet is long and carries a lot of detail (the full list of conditions that bring back the whole reviewer list). It could be split into two bullets.

Evidence: plugins/factory/README.md:251
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [correctness] `test_a_restart_round_reviews_in_full` still passes only because the restart round never gets a record.

tests/test_factory_loop.py:1924: `test_a_restart_round_reviews_in_full` still passes only because the restart round never gets a record. It doesn't show a restart round with a forged or stale record staying full. The new R4 test now covers a restart round with a real record.

Evidence: tests/test_factory_loop.py:1924
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F8. [nit] [correctness] `test_a_restart_round_reviews_in_full` still passes only because the restart round never gets a record.

tests/test_factory_loop.py:1924: `test_a_restart_round_reviews_in_full` still passes only because the restart round never gets a record. This is the same nit as last round.

Evidence: tests/test_factory_loop.py:1924
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F9. [nit] [context] the new bullet runs long and could be split in two, with the conditions that bring back the whole reviewer list as the second.

plugins/factory/README.md:251: the new bullet runs long and could be split in two, with the conditions that bring back the whole reviewer list as the second.

Evidence: plugins/factory/README.md:251
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
