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

## F1. [nit] [correctness] `landing_facts()` has two near-identical dict builders for ready and nearly-ready changes; a small helper would remove the repetition

plugins/factory/scripts/factory.py:7944: `landing_facts()` has two near-identical dict builders for ready and nearly-ready changes; a small helper would remove the repetition

Evidence: plugins/factory/scripts/factory.py:7944
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [important] [correctness] R8 says `train --aside <NNN>` is refused unless the last reading named `patch-aside`, and always under autopilot.

tests/test_train.py: R8 says `train --aside <NNN>` is refused unless the last reading named `patch-aside`, and always under autopilot. The only caller in the tests is `tests/train_driver.py:224`, and it passes the change the reading just named. Add a test that runs `cmd_train(aside=…)` with no `patch-aside` reading. It should assert a refusal that writes no `build/patch-<k>.aside.md` and leaves the worktree untouched. Add a second case with `autopilot_running` patched to True, as the neighbouring tests do. Either guard (`mine["aside"]`, `autopilot_running`) can be deleted today without a test failing.

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: fixed
By: test

## F3. [important] [correctness] R8 says a set-aside round "counts towards `TRAIN_PATCHES`, is never amended (`patch_unamended()`), never carried when a change is put back (`_round_diffs()`), and never read as a stop".

tests/test_train.py: R8 says a set-aside round "counts towards `TRAIN_PATCHES`, is never amended (`patch_unamended()`), never carried when a change is put back (`_round_diffs()`), and never read as a stop". `test_rounds_sharing_a_path_set_the_upper_aside_and_run_it_again` covers the amend side through the commit message. Nothing covers the cap count, the put-back carry or the stop reading. Add the following:

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: fixed
By: test

## F4. [important] [correctness] `test_a_round_paired_below_is_gated_at_the_tip` doesn't cover R6's "its reviewers run as today, `test` included for a red".

tests/test_patch_round.py: `test_a_round_paired_below_is_gated_at_the_tip` doesn't cover R6's "its reviewers run as today, `test` included for a red". It stops after `_reviewed(root, capsys, v["missing"])` without asserting that `missing` includes `test`. Assert the paired round's `missing` roles equal those of an unpaired round with the same red.

Evidence: tests/test_patch_round.py
Class: test review, round 1
Disposition: fixed
By: test

## F5. [important] [correctness] R9 says a red tip holding none of the paired `FAULT`'s evidence lines "takes today's path".

tests/test_train.py: R9 says a red tip holding none of the paired `FAULT`'s evidence lines "takes today's path". `test_a_red_tip_after_a_pair_runs_the_upper_round_again` covers the rerun and the second red bisecting, and R19's test covers `_pair_rerun()` directly. But no integration case has a red tip after a pair that holds none of the evidence lines. Add one asserting it takes the marshal or bisect path, not a rerun. Without it, `_pair_rerun()` could return the upper change for every red and the suite would still pass.

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: fixed
By: test

## F6. [nit] [context] plugins/factory/README.md:992 (the `handback` row): `stage <NNN> test` and a patch round's `done` now print a `landing` block of facts.

plugins/factory/README.md:992 (the `handback` row): `stage <NNN> test` and a patch round's `done` now print a `landing` block of facts. Only `skills/build/SKILL.md` and `patch-round.md` say so, and the README row doesn't. One clause would let a README reader find it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [context] docs/REFERENCE.md:1867-1870 and plugins/factory/README.md:345: the added text leaves one overlong line each, where the paragraph was wrapped near 100 columns.

docs/REFERENCE.md:1867-1870 and plugins/factory/README.md:345: the added text leaves one overlong line each, where the paragraph was wrapped near 100 columns. Re-wrapping is cosmetic.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F8. [nit] [context] the last line runs past the wrap width.

plugins/factory/skills/build/patch-round.md:51: the last line runs past the wrap width.

Evidence: plugins/factory/skills/build/patch-round.md:51
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F9. [nit] [context] docs/REFERENCE.md:1867-1870 and plugins/factory/README.md:345: the added text leaves one overlong line each, where the paragraph was wrapped near 100 columns (REFERENCE.md:1870 is 116 characters, README.md:345 is 124).

docs/REFERENCE.md:1867-1870 and plugins/factory/README.md:345: the added text leaves one overlong line each, where the paragraph was wrapped near 100 columns (REFERENCE.md:1870 is 116 characters, README.md:345 is 124). Re-wrapping is cosmetic.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F10. [nit] [context] the last line runs past the wrap width, at 116 characters.

plugins/factory/skills/build/patch-round.md:53: the last line runs past the wrap width, at 116 characters.

Evidence: plugins/factory/skills/build/patch-round.md:53
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
