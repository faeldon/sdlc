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

## F1. [nit] [correctness] if `_say_fixed()` fails, or the process dies after `_amend_record()`, a rerun of `land-fix --commit` finds nothing changed and never reaches `_say_fixed()`.

plugins/factory/scripts/landing.py:2199: if `_say_fixed()` fails, or the process dies after `_amend_record()`, a rerun of `land-fix --commit` finds nothing changed and never reaches `_say_fixed()`. It then refuses as "the builder changed nothing", so the paragraph can't be added on a retry

Evidence: plugins/factory/scripts/landing.py:2199
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] R6's "second conflict" case greps one source line of `cmd_resolve()` rather than driving the stop, so rewrapping that string breaks the test, and an unreachable message would still pass it

tests/test_land.py:5262: R6's "second conflict" case greps one source line of `cmd_resolve()` rather than driving the stop, so rewrapping that string breaks the test, and an unreachable message would still pass it

Evidence: tests/test_land.py:5262
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] every kept line in the new tests comes from `behaviour`, so no test shows `kept_at_landing()` reading a change kept from another reviewer, or from two at once, with each `<role>:` prefix in the offer

tests/test_land.py:5043: every kept line in the new tests comes from `behaviour`, so no test shows `kept_at_landing()` reading a change kept from another reviewer, or from two at once, with each `<role>:` prefix in the offer

Evidence: tests/test_land.py:5043
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [correctness] no case has `land-10` beside `land-9`, so sorting the round folders by name instead of number would still pass

tests/test_land.py:5068: no case has `land-10` beside `land-9`, so sorting the round folders by name instead of number would still pass

Evidence: tests/test_land.py:5068
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [correctness] if `_say_fixed` fails after `_amend_record` has succeeded, a rerun of `land-fix --commit` finds nothing changed and takes the already-made path, so the paragraph is never added; no test covers that failure

plugins/factory/scripts/landing.py:2199: if `_say_fixed` fails after `_amend_record` has succeeded, a rerun of `land-fix --commit` finds nothing changed and takes the already-made path, so the paragraph is never added; no test covers that failure

Evidence: plugins/factory/scripts/landing.py:2199
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [context] the list of risk signals names "a fix made while landing" but not the new `kept` signal (changes the last landing review kept).

plugins/factory/README.md:197: the list of risk signals names "a fix made while landing" but not the new `kept` signal (changes the last landing review kept). The paragraph just above says such a landing "is never clear", so nothing is false, but adding it would keep the list complete.

Evidence: plugins/factory/README.md:197
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: docs

## F7. [nit] [context] `Fixed while landing (land-<n>): <the words>` is described only for a kept change's fix.

plugins/factory/README.md:187: `Fixed while landing (land-<n>): <the words>` is described only for a kept change's fix. `land-fix --commit` adds it for every landing fix that amends something, so the sentence belongs with the general `yes, with a change` fix text just above.

Evidence: plugins/factory/README.md:187
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: docs

## F8. [nit] [context] a kept change whose first landing approved itself (`by=auto`) still stops at `land --close` after its fix, and needs `/sdlc:close <NNN>` by hand.

plugins/factory/README.md:184: a kept change whose first landing approved itself (`by=auto`) still stops at `land --close` after its fix, and needs `/sdlc:close <NNN>` by hand. The paragraph could say so. This is the build's open D1, so the wording depends on how that is answered.

Evidence: plugins/factory/README.md:184
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: docs

## F9. [important] [contract] `_relanded_by_person()` runs `git commit --amend -F -` before `_amend_record()` has refused anything dirty outside the change's folder, and a plain amend commits whatever is in the index.

plugins/factory/scripts/landing.py:2264: `_relanded_by_person()` runs `git commit --amend -F -` before `_amend_record()` has refused anything dirty outside the change's folder, and a plain amend commits whatever is in the index. A file staged in the change's worktree after its gate and review would go into the landing commit, `_amend_record()` would then find it clean, and close would put it on the base branch ungated and unreviewed, under `by=person`. Add `--only` to this amend, which with `--amend` and no paths rewrites just the message, so `_amend_record()` still refuses the stray file. Add a test that stages a file outside the folder before `land --close` of a relanded change and asserts that close refuses and `HEAD` doesn't hold the file.

Evidence: plugins/factory/scripts/landing.py:2264
Class: code review, round 2
Disposition: fixed
By: code

## F10. [pre-existing] [contract] the only check on `--by person` for `train --begin` is that the skill passes it after the person's yes.

plugins/factory/scripts/landing.py:1645: the only check on `--by person` for `train --begin` is that the skill passes it after the person's yes. `factory.by_refusal()` stops a process from falsely claiming to be autopilot, but nothing stops one from falsely claiming to be the person. Any same-user process can begin a `by=person` train. That already means it can write `Sdlc-Landed: by=person` on a new landing. This change also lets that train rewrite an earlier commit's `by=auto` (D2). This is the trust model the repo already states, so it is filed for later and not reworked here.

Evidence: plugins/factory/scripts/landing.py:1645
Class: security review, round 2
Disposition: recorded
By: security

## F11. [nit] [contract] `_relanded_by_person()` and `_say_fixed()` duplicate the stdin amend call.

plugins/factory/scripts/landing.py:2263: `_relanded_by_person()` and `_say_fixed()` duplicate the stdin amend call. A shared `_amend_message(root, text)` would put the error handling in one place

Evidence: plugins/factory/scripts/landing.py:2263
Class: security review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F12. [important] [correctness] no test fails if `_relanded_by_person()` loses either guard (`by != "person"` or `not relanded`), so an `auto` or `autopilot` landing could be recorded as the person's; add one that calls it on a `by=auto` landing commit under a live train entry for each case (an `auto` train and an `autopilot` train with `relanded` true, and a `person` train with `relanded` false) and asserts the message is unchanged, then a `person` + `relanded` case on a `by=autopilot impact=… proposed=…` line asserting only `by=` becomes `person`

tests/test_train.py: no test fails if `_relanded_by_person()` loses either guard (`by != "person"` or `not relanded`), so an `auto` or `autopilot` landing could be recorded as the person's; add one that calls it on a `by=auto` landing commit under a live train entry for each case (an `auto` train and an `autopilot` train with `relanded` true, and a `person` train with `relanded` false) and asserts the message is unchanged, then a `person` + `relanded` case on a `by=autopilot impact=… proposed=…` line asserting only `by=` becomes `person`

Evidence: tests/test_train.py
Class: test review, round 2
Disposition: fixed
By: test

## F13. [nit] [context] the `Sdlc-Landed: by=person` rewrite is described only for a change ejected for kept changes.

plugins/factory/README.md:188: the `Sdlc-Landed: by=person` rewrite is described only for a change ejected for kept changes. `_relanded_by_person()` applies it to any change an earlier landing committed that a train you began takes again, such as one the gate ejected. Nothing there is false, and the docstring of `cmd_land_close()` states the wider rule, but the sentence could say it too.

Evidence: plugins/factory/README.md:188
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F14. [nit] [correctness] `_relanded_by_person()` amends the commit before `cmd_land_close()` has checked that this change is the next to close, so a refused out-of-order close still rewrites its message; call it after that refusal, and before `by_` is read

plugins/factory/scripts/landing.py:2052: `_relanded_by_person()` amends the commit before `cmd_land_close()` has checked that this change is the next to close, so a refused out-of-order close still rewrites its message; call it after that refusal, and before `by_` is read

Evidence: plugins/factory/scripts/landing.py:2052
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F15. [nit] [correctness] the new call sits between the comment about a batch that passed itself ("Read before the amend moves `HEAD`") and the check it describes; move the call, with `num`, above that comment

plugins/factory/scripts/landing.py:2051: the new call sits between the comment about a batch that passed itself ("Read before the amend moves `HEAD`") and the check it describes; move the call, with `num`, above that comment

Evidence: plugins/factory/scripts/landing.py:2051
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F16. [nit] [contract] `_relanded_by_person()` and `_say_fixed()` both make the same stdin amend call; a shared `_amend_message(root, text)` would put the error handling in one place

plugins/factory/scripts/landing.py:2263: `_relanded_by_person()` and `_say_fixed()` both make the same stdin amend call; a shared `_amend_message(root, text)` would put the error handling in one place

Evidence: plugins/factory/scripts/landing.py:2263
Class: security review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: security

## F17. [nit] [correctness] every kept line in the new tests comes from `behaviour`, so no test shows `kept_at_landing()` reading a change kept from another reviewer, or from two at once, with each `<role>:` prefix in the offer

tests/test_land.py:5176: every kept line in the new tests comes from `behaviour`, so no test shows `kept_at_landing()` reading a change kept from another reviewer, or from two at once, with each `<role>:` prefix in the offer

Evidence: tests/test_land.py:5176
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F18. [nit] [correctness] no case has `land-10` beside `land-9`, so sorting the round folders by name instead of number would still pass

tests/test_land.py:5206: no case has `land-10` beside `land-9`, so sorting the round folders by name instead of number would still pass

Evidence: tests/test_land.py:5206
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F19. [nit] [correctness] if `_say_fixed` fails after `_amend_record` has succeeded, a rerun of `land-fix --commit` finds nothing changed and takes the already-made path, so the paragraph is never added; no test covers that failure

plugins/factory/scripts/landing.py:2253: if `_say_fixed` fails after `_amend_record` has succeeded, a rerun of `land-fix --commit` finds nothing changed and takes the already-made path, so the paragraph is never added; no test covers that failure

Evidence: plugins/factory/scripts/landing.py:2253
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test
