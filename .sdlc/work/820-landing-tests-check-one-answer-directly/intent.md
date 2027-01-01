---
id: 820
slug: landing-tests-check-one-answer-directly
tier: 2
impact: none
stage: shipped
created: 2027-01-01
opened: 2027-01-01T05:34Z
updated: 2027-01-01
shipped: 2027-01-01
idea: [2027-01-01-10, 2027-01-01-11]
depends_on:
serves: none
origin: self
---

# 820 — Landing tests check one answer directly, not with a whole landing

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Three files hold about a fifth of the suite's test time: `tests/test_train_marshal.py` (759 of 8,589
worker seconds), `tests/test_pull_request.py` (480) and `tests/test_train_gate.py` (455), in the run
recorded at ce538709. Much of it proves one answer the slow way.

- **The landing train's tests drive a whole landing**, often three changes at 3.5 to 4 seconds each,
  to check one refusal, one ruling or one reuse of a gate, which a direct call to the function that
  decides it could check.
- **The pull-request tests build and land a whole change** for cases that end in the same state, or
  take the same branch of the code, as the case beside them.

The survey of 2027-01-01 read all three files, and a second reader tried to refute each finding. What
held comes to about 433 worker seconds: 162, 190 and 81.

One assert is also too weak to fail: `tests/test_pull_request.py:1396` accepts `None` or `"waiting"`
where close has already refused, so it passes whatever close says.

## Outcome

- A rule the landing decides in one function is checked by calling that function, and each kind of
  answer keeps one whole landing that proves it is wired in.
- Each distinct state a pull-request landing can stop in has one case, not two.
- Every rule these tests cover today is still covered, and each replacement fails when the rule it
  checks is taken out of the code.
- The assert at line 1396 checks the refusal itself: its exit code, its words, and no `pr_gate`.
- The three files take about 433 fewer worker seconds, 5% of the suite. That is about 25 seconds on
  the clock at best, on about 17 workers.

## Adds or removes

It removes: whole landings, duplicate cases and repeated commands. It adds tables of direct calls in
their place, and no production code, helper layer or fixture. Nothing underneath needs to change,
since every function named can already be called directly.

## Affected

- **Area:** the tests of the landing train and of landing through a pull request
- **Files & components:** `tests/test_train_marshal.py`, `tests/test_train_gate.py`,
  `tests/test_pull_request.py`; `tests/test_train_patch.py` and `tests/test_factory_gate.py`, which
  take in asserts moved from them; `tests/in_process.py`, whose `REAL_PROCESS_TESTS` names one test
  that changes
- **Downstream:** a dozen test files import `test_pull_request` for its helpers, so those keep their
  names and behaviour. No host reads any of this
- **Contracts:** none changed. The tests touched hold the policy doc's *Closing*, *Landing through a
  pull request* and *The factory* rules, so a cut that loses one is the risk here

## Constraints

- No production code changes.
- Each test removed is named in the spec, with the test that still covers what it covered, or with
  what is lost said plainly.
- A direct call that expects "refused" or `None` has a case beside it that is accepted or found, or
  it can pass for the wrong reason.
- `test_a_green_train_of_three_gates_once` stays as it is: it holds the train's git-call bounds.
- Tests these cuts lean on must stay: `tests/test_train_loop.py:418`, and in
  `tests/test_train_marshal.py` the plan refusal at 287.
- Copying a ready-made repo between tests is out of scope. It is 2027-01-01-13, which waits on this.

## Open questions

- ~~The 53.8 second test (`tests/test_train_marshal.py:1577`) is the only real `train --run` that
  lands a pair of fixes made together. Should it stop after the two builders meet?~~ Resolved: yes,
  the person's answer (R3). The test at 1609 lands the pair in process, and
  `tests/test_train_loop.py:976` proves the real loop starts a group together.
- ~~The nine gate-reuse cases that become a table include a change put back, patched, and stacked
  again on a base that moved, end to end. Is a table that really re-stacks the tip enough, or does
  one drive of it stay?~~ Resolved: the `moved-base` drive stays, the person's answer (R8).
- ~~How does the change show that a replacement fails without its rule, when the rule is never
  removed in what lands?~~ Resolved: the builder makes each of the spec's 37 breaks in its worktree,
  sees the named test fail, restores the file and reports it (R27). Nothing reruns them at landing.
- ~~How is the saving checked, when test times vary with the machine's load?~~ Resolved: by no
  requirement. The person reads worker seconds from a rebuilt suite record (the spec's Verification).
- ~~814 is being built now and moves code in `plugins/factory/scripts/train.py` and
  `patch_round.py`. Does any function named here move with it?~~ Resolved: no. Both edit
  `tests/test_train_patch.py`, so a text conflict is possible there.
