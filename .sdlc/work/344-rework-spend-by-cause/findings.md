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

## F1. [important] [correctness] each cause's dollars are rounded to 4 places on their own, so the causes don't add up to `waste.parts.rework.usd`, which breaks R7.

scripts/retro.py:921: each cause's dollars are rounded to 4 places on their own, so the causes don't add up to `waste.parts.rework.usd`, which breaks R7. A $0.10 run split three ways gives 0.0333 × 3 = 0.0999 against a part of 0.1 (I reproduced the shares). Keep 6 places in the block (`round(..., 6)`), so the 4-place rounding of the sum matches the part. Round to 4 only for display in `_rework_text()`. Add a test with a three-way split that fails on the current code.

Evidence: scripts/retro.py:921
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] `rounds` counts `(change, None)` as a round sent back.

scripts/retro.py:924: `rounds` counts `(change, None)` as a round sent back. `sent` is None for a row with no task or round, a follower with no sender and an unknown task, so `unattributed` reports rounds that don't exist. R7 counts distinct (change, round sent back) pairs. Count only shares with `s["sent"] is not None`, and add an assertion on a change whose only rework row has no sender (`rounds` 0, `runs` 1).

Evidence: scripts/retro.py:924
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] the report line reads "1 rounds, 1 runs"; word the singular

scripts/retro.py:2513: the report line reads "1 rounds, 1 runs"; word the singular

Evidence: scripts/retro.py:2513
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [important] [correctness] R3 has no test with a sender outside the `rework` part, such as a first-round `decided` or `direct` run, which `ROUND_PURPOSE` records as `build`; limiting `senders` in `rework_causes()` to `rework`-part rows would still pass every test, so add rows `build` round 1, `decided` round 1 with purpose `build`, `review` round 2 with purpose `rework`, assert the review is wholly `answer` with `sent` 1, and add a later-round `build` follower, which R3 names and no test covers

tests/test_retro.py: R3 has no test with a sender outside the `rework` part, such as a first-round `decided` or `direct` run, which `ROUND_PURPOSE` records as `build`; limiting `senders` in `rework_causes()` to `rework`-part rows would still pass every test, so add rows `build` round 1, `decided` round 1 with purpose `build`, `review` round 2 with purpose `rework`, assert the review is wholly `answer` with `sent` 1, and add a later-round `build` follower, which R3 names and no test covers

Evidence: tests/test_retro.py
Class: test review, round 1
Disposition: fixed
By: test

## F5. [important] [correctness] R7's `rounds` and `changes` are 1 for every cause in `_rework_window`, so `rounds = changes`, or either fixed at 1, passes; add a case where one cause has two rounds sent back in one change and also appears in a second change, and assert `rounds` 3 and `changes` 2

tests/test_retro.py: R7's `rounds` and `changes` are 1 for every cause in `_rework_window`, so `rounds = changes`, or either fixed at 1, passes; add a case where one cause has two rounds sent back in one change and also appears in a second change, and assert `rounds` 3 and `changes` 2

Evidence: tests/test_retro.py
Class: test review, round 1
Disposition: fixed
By: test

## F6. [important] [correctness] R9's "`other` and `unattributed` last" cannot fail, because `unattributed` ($0.5) already sorts last by dollars (tied with `test`, after it in insertion order) and `other` is absent; deleting `rank` in `_rework_text()` still passes, so render a block where `other` and `unattributed` have the most dollars and assert they print last

tests/test_retro.py: R9's "`other` and `unattributed` last" cannot fail, because `unattributed` ($0.5) already sorts last by dollars (tied with `test`, after it in insertion order) and `other` is absent; deleting `rank` in `_rework_text()` still passes, so render a block where `other` and `unattributed` have the most dollars and assert they print last

Evidence: tests/test_retro.py
Class: test review, round 1
Disposition: fixed
By: test

## F7. [important] [correctness] R5's "leftover units go to the largest remainders" has no test that would fail without it, because every leftover in the tests also goes to the cause first in `REWORK_CAUSES`; add KEPT one `code` and two `test` on a $0.10 run and assert `code` 0.033333, `test` 0.066667

tests/test_retro.py: R5's "leftover units go to the largest remainders" has no test that would fail without it, because every leftover in the tests also goes to the cause first in `REWORK_CAUSES`; add KEPT one `code` and two `test` on a $0.10 run and assert `code` 0.033333, `test` 0.066667

Evidence: tests/test_retro.py
Class: test review, round 1
Disposition: fixed
By: test

## F8. [important] [correctness] R7's "the block covers the same changes as `waste`" is untested, because no fixture has a change left out of `waste` that has a `rework`-part row; passing `read` instead of the weighed changes to `_rework_causes()` still passes, so add to the window a change with one row with no purpose and one `rework` run, and assert `causes`, `n` and the sums against `parts.rework` don't move

tests/test_retro.py: R7's "the block covers the same changes as `waste`" is untested, because no fixture has a change left out of `waste` that has a `rework`-part row; passing `read` instead of the weighed changes to `_rework_causes()` still passes, so add to the window a change with one row with no purpose and one `rework` run, and assert `causes`, `n` and the sums against `parts.rework` don't move

Evidence: tests/test_retro.py
Class: test review, round 1
Disposition: fixed
By: test

## F9. [nit] [correctness] no change has two different `unattributed` reasons, so the `REWORK_MISSING` priority order the design states is untested

tests/test_retro.py:4576: no change has two different `unattributed` reasons, so the `REWORK_MISSING` priority order the design states is untested

Evidence: tests/test_retro.py:4576
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F10. [nit] [context] "`changes`, each change's own figures, is printed only with `--metrics`" now comes right after `causes`' own `changes` key, which is always printed.

docs/REFERENCE.md:1704: "`changes`, each change's own figures, is printed only with `--metrics`" now comes right after `causes`' own `changes` key, which is always printed. Writing `cost.changes` would keep the two apart.

Evidence: docs/REFERENCE.md:1704
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F11. [nit] [context] `rounds` is described as each change's "round sent back that gave it a share".

docs/REFERENCE.md:1697: `rounds` is described as each change's "round sent back that gave it a share". For `unattributed` runs with no sender, or no `task`/`round`, `sent` is None, and `_rework_causes()` still counts that as one round per change (`scripts/retro.py`, the `(name, s["sent"])` set). Either the code should skip None or the sentence should say so. I read this from the code and didn't run it.

Evidence: docs/REFERENCE.md:1697
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F12. [nit] [correctness] no change has two different `unattributed` reasons, so the `REWORK_MISSING` priority order the design states is untested

tests/test_retro.py:4981: no change has two different `unattributed` reasons, so the `REWORK_MISSING` priority order the design states is untested

Evidence: tests/test_retro.py:4981
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test
