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

## F1. [important] [correctness] No test would fail if the order and identity half of `_stack_matches()` (the `all(...

tests/test_train.py:4262: No test would fail if the order and identity half of `_stack_matches()` (the `all(... has ...)` at `plugins/factory/scripts/landing.py:3798`) were deleted. The `changed-batch` case adds a change, so it is refused earlier by the `rev-list --count` check. The intent names a reordered batch as a case that must run the build in full. Add a case where the green build ran on `[aa, bb]` and the rerun has the same count in another order (or a different change below the tip), with a docs-only fix, and assert that `build` is named and nothing is reused.

Evidence: tests/test_train.py:4262
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [contract] No test would fail if `not factory.vouched(tree, folder, path)` were dropped from `_reusable_build()` (`plugins/factory/scripts/landing.py:3829`), so a PASS written by hand into an earlier `build/land-<k>.build.md` could skip the slow gate and the suite would stay green.

tests/test_train.py:4262: No test would fail if `not factory.vouched(tree, folder, path)` were dropped from `_reusable_build()` (`plugins/factory/scripts/landing.py:3829`), so a PASS written by hand into an earlier `build/land-<k>.build.md` could skip the slow gate and the suite would stay green. `_read_builds()`'s forged check doesn't cover this, because it reads only the current round's record. Add a test on the `_kept_then_fixed` harness that rewrites `build/land-1.build.md` unvouched before the second train (or removes its ledger line), and assert that the build runs in full.

Evidence: tests/test_train.py:4262
Class: code review, round 1
Disposition: fixed
By: code

## F3. [important] [correctness] The intent requires a full run when `build_when` is unset and when it is not a valid regex.

tests/test_train.py:4262: The intent requires a full run when `build_when` is unset and when it is not a valid regex. The code has both branches (`plugins/factory/scripts/landing.py:3818-3823`), but no test puts either through a reuse-eligible docs-only fix. This matters because `build_due()` returns True in both cases, so these two guards alone stop a reuse. Add `when` as a harness parameter and parametrize both (unset, and e.g. `"("`), asserting that `build` is named and nothing is reused.

Evidence: tests/test_train.py:4262
Class: code review, round 1
Disposition: fixed
By: code

## F4. [nit] [correctness] a newer vouched FAIL on a stack that matches is skipped, so an older PASS can be reused over a more recent red build of content `build_when` can't tell apart (for example, a red run from before this change shipped); stop looking once a newer matching attempt is red

plugins/factory/scripts/landing.py:3833: a newer vouched FAIL on a stack that matches is skipped, so an older PASS can be reused over a more recent red build of content `build_when` can't tell apart (for example, a red run from before this change shipped); stop looking once a newer matching attempt is red

Evidence: plugins/factory/scripts/landing.py:3833
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [nit] [correctness] `aa` is bound only to be `del`eted; call `_ready(...)` without assigning it

tests/test_train.py:4230: `aa` is bound only to be `del`eted; call `_ready(...)` without assigning it

Evidence: tests/test_train.py:4230
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F6. [important] [correctness] nothing tests that an unvouched earlier build record is refused.

tests/test_train.py: nothing tests that an unvouched earlier build record is refused. Delete `or not factory.vouched(tree, folder, path)` from `_reusable_build()` and all five new tests still pass. Add a case where the earlier `build/land-1.build.md` is edited or forged after the script wrote it, then rerun with the docs-only fix, and assert the train names `build` and writes no `Reused:` attempt.

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: fixed
By: test

## F7. [important] [correctness] the outcome's "reordered" full run has no test.

tests/test_train.py: the outcome's "reordered" full run has no test. The `changed-batch` case adds a change, so the commit count alone rejects it, and deleting the `all(has(...) and not has(...))` folder check from `_stack_matches()` leaves every test green. Add a test with the same base and the same number of commits, but the changes in another order (two changes swapped), and assert there is no reuse. Calling `_stack_matches()` on a real two-commit stack with `live` in both orders is enough.

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: fixed
By: test

## F8. [important] [correctness] the outcome's "`build_when` is unset or not a valid regex" full run has no test in either shape.

tests/test_train.py: the outcome's "`build_when` is unset or not a valid regex" full run has no test in either shape. Add both (unset with a sensitive path that makes the build due, and an invalid regex such as `"("`) after a green land-1 build and a docs-only fix, and assert `build` is named and nothing is reused.

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: fixed
By: test

## F9. [important] [correctness] only a PASS may be reused, but no test has a non-PASS attempt as the candidate.

tests/test_train.py: only a PASS may be reused, but no test has a non-PASS attempt as the candidate. Delete `attempt["verdict"] != "PASS" or` and the suite stays green, which would let a red slow gate be reused as green. Add a case where the earlier train's only build attempt on a matching stack is a vouched FAIL, rerun with a docs-only fix, and assert the build runs.

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: fixed
By: test

## F10. [important] [correctness] "the loop's output says so" has no test.

tests/test_train.py: "the loop's output says so" has no test. Deleting the `train: build reused from …` print in `_run_steps()` fails nothing, because `drive_train` never goes through the loop and the docs-only test asserts only the reading's `reused` key. Add a test that runs `_run_steps()` (or `train --run`) over a reading with `reused` and asserts that line on stderr.

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: fixed
By: test

## F11. [nit] [correctness] the reuse skips an attempt whose `Command:` differs from the base's `[commands] build`, and skips a `Reused:` attempt as a source; neither rule has a case

tests/test_train.py:4269: the reuse skips an attempt whose `Command:` differs from the base's `[commands] build`, and skips a `Reused:` attempt as a source; neither rule has a case

Evidence: tests/test_train.py:4269
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F12. [nit] [correctness] the reuse test could assert the tip's `check` gate step still ran, since the intent says `check` always runs

tests/test_train.py:4248: the reuse test could assert the tip's `check` gate step still ran, since the intent says `check` always runs

Evidence: tests/test_train.py:4248
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F13. [nit] [correctness] `aa` is created and then only `del`eted; drop the binding and the `del`

tests/test_train.py:4233: `aa` is created and then only `del`eted; drop the binding and the `del`

Evidence: tests/test_train.py:4233
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F14. [nit] [context] the `build` step's description (and the WAIT's "its slow gate run once at the tip", line 154) doesn't mention that an earlier landing's green build may be reused instead.

plugins/factory/skills/land/SKILL.md:282: the `build` step's description (and the WAIT's "its slow gate run once at the tip", line 154) doesn't mention that an earlier landing's green build may be reused instead. A clause pointing at the factory README's rule would keep them in step.

Evidence: plugins/factory/skills/land/SKILL.md:282
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F15. [nit] [context] the added sentence leaves lines 453–454 unevenly wrapped (one long line, then a short `whole repo:` line).

docs/REFERENCE.md:453: the added sentence leaves lines 453–454 unevenly wrapped (one long line, then a short `whole repo:` line). Reflowing the paragraph would fix it.

Evidence: docs/REFERENCE.md:453
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
