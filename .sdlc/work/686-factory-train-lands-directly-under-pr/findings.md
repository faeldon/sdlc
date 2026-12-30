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

## F1. [nit] [correctness] plugins/factory/scripts/landing.py:`_direct_closed`: when a close fails for a reason that has nothing to do with the remote (a dirty worktree, say) and close has no record, the stop message still says "Nothing landed: run `git pull --ff-only`".

plugins/factory/scripts/landing.py:`_direct_closed`: when a close fails for a reason that has nothing to do with the remote (a dirty worktree, say) and close has no record, the stop message still says "Nothing landed: run `git pull --ff-only`". The pull is only the way on after a lost race. Wording it as "if close named a moved base, pull first" would be more accurate.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [pre-existing] [contract] `train --begin --by person` (with or without `--way`) isn't refused in an agent's session (`AGENT_SESSION_ENV`), though recording the question it follows is; a guard like `asking_refusal()`'s at begin would close it for every way.

plugins/factory/scripts/train.py:858: `train --begin --by person` (with or without `--way`) isn't refused in an agent's session (`AGENT_SESSION_ENV`), though recording the question it follows is; a guard like `asking_refusal()`'s at begin would close it for every way.

Evidence: plugins/factory/scripts/train.py:858
Class: security review, round 1
Disposition: recorded
By: security

## F3. [important] [correctness] R11 has two branches with no test.

tests/test_land_direct_train.py: R11 has two branches with no test. Add one where a marked change's `close --check` reports no record, and assert the mark is cleared and the step goes on as a first direct close. Add one where `--check` is unreadable, and assert the mark is kept and the refusal names `/sdlc:close <NNN>`. The "no record" branch of `_direct_resume()` (`landing.py` ~4130) and its unreadable branch (~4134) could each be deleted and the suite would stay green. Only the "record found" branch is covered. A monkeypatch of `landing._close_check`, as the fold case at line 455 does, is enough.

Evidence: tests/test_land_direct_train.py
Class: test review, round 1
Disposition: fixed
By: test

## F4. [nit] [context] the list of `train` flags names `--eject`, `--stop`, `--patch` and `--aside` but not the new `--way direct`.

plugins/factory/README.md:2102: the list of `train` flags names `--eject`, `--stop`, `--patch` and `--aside` but not the new `--way direct`. It is described at line 281, so this is only a pointer.

Evidence: plugins/factory/README.md:2102
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [correctness] when close fails for a reason that has nothing to do with the remote (a dirty worktree, say) and close has no record, the stop message still says "Nothing landed: run `git pull --ff-only`".

plugins/factory/scripts/landing.py:4115: when close fails for a reason that has nothing to do with the remote (a dirty worktree, say) and close has no record, the stop message still says "Nothing landed: run `git pull --ff-only`". The pull is only the way on after a lost race. Wording it as "if close named a moved base, pull first" would be more accurate.

Evidence: plugins/factory/scripts/landing.py:4115
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code
