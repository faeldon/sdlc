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

## F1. [nit] [correctness] the set of kept rounds that done ask records name is built here and again in `patch_round.patch_kept()`; one helper would keep "offered" and "signalled" from drifting apart

plugins/factory/scripts/landing.py:1527: the set of kept rounds that done ask records name is built here and again in `patch_round.patch_kept()`; one helper would keep "offered" and "signalled" from drifting apart

Evidence: plugins/factory/scripts/landing.py:1527
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [important] [contract] `patch_unreviewed()` leaves out every path `_unlanded()` calls one that "can never land", but on a put-back change that path does land.

plugins/factory/scripts/landing.py:1147: `patch_unreviewed()` leaves out every path `_unlanded()` calls one that "can never land", but on a put-back change that path does land. `_amend_patch()` stages all of `_patch_item()`'s paths without that filter. So when an unreviewed patch round adds an untracked file that the base's `.gitignore` ignores and the branch's older one doesn't, no signal names it, and `land --by auto` commits it. I reproduced this: after a round that added only `out/evil.py`, `land-check` gave `clear: true` with no signals, `land --by auto` returned `committed`, and `HEAD` held `out/evil.py`. Code no reviewer or person saw goes into the landing commit, which is the bypass R5 is meant to close. If the round also touched other files, the signal lists those and leaves this one out. The new test misses it because it deletes `out/gate.log` just before `land`. Fix: drop `_unlanded()` paths in `_patch_item()` itself, so the signal, the `.amended` record and the staging share one list and the file stays in the worktree, as `ship --leave` does. Then remove the `unlink()` in `test_a_put_back_changes_unreviewed_patch_is_a_signal` and assert `out/gate.log` is not in `HEAD`. If the amend must stay as it is, don't subtract `_unlanded()` in `patch_unreviewed()`.

Evidence: plugins/factory/scripts/landing.py:1147
Class: security review, round 1
Disposition: fixed
By: security

## F3. [nit] [correctness] no test stops the second round on its own review changes and then expects both rounds' lines.

tests/test_patch_round.py:478: no test stops the second round on its own review changes and then expects both rounds' lines. Restoring the old `break` after the first round with review changes in `patch_kept()` would still pass both new tests, since round 2 there stops on a red gate with no review. Add a case where rounds 1 and 2 each stop with a `- CHANGE:` and the third ask holds both

Evidence: tests/test_patch_round.py:478
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F4. [nit] [correctness] `test_every_reader_says_what_its_cell_does` asks all nine readers of one fixture, and `_gate` and `_agent` can write records before `needs_of`, `column` and the later readers read it.

tests/test_patch_lifecycle.py:221: `test_every_reader_says_what_its_cell_does` asks all nine readers of one fixture, and `_gate` and `_agent` can write records before `needs_of`, `column` and the later readers read it. Those cells therefore depend on the table's order; give the two writing readers their own fixture, or ask them last

Evidence: tests/test_patch_lifecycle.py:221
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [context] the new "as a running patch round is" sits inside a sentence that sends the change back to `/sdlc-factory:build NNN` so a patch round can build it, but a running round is something to wait for.

docs/REFERENCE.md:1244: the new "as a running patch round is" sits inside a sentence that sends the change back to `/sdlc-factory:build NNN` so a patch round can build it, but a running round is something to wait for. A short separate sentence ("A running patch round gives the same signal and is waited for") would be clearer.

Evidence: docs/REFERENCE.md:1244
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [correctness] no test covers the new "git couldn't read which of patch round <k>'s paths it tracks" return; stand in a `_git_z` that returns None for `ls-files` and assert `patch_unreviewed()` is None

plugins/factory/scripts/landing.py:3031: no test covers the new "git couldn't read which of patch round <k>'s paths it tracks" return; stand in a `_git_z` that returns None for `ls-files` and assert `patch_unreviewed()` is None

Evidence: plugins/factory/scripts/landing.py:3031
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test
