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

## F1. [nit] [contract] `at.read_bytes()` loads each untracked file whole, so a very large stray that isn't ignored is held in memory at each refusal and each reading after it; feeding the digest in chunks would bound that.

plugins/factory/scripts/train.py:286: `at.read_bytes()` loads each untracked file whole, so a very large stray that isn't ignored is held in memory at each refusal and each reading after it; feeding the digest in chunks would bound that.

Evidence: plugins/factory/scripts/train.py:286
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F2. [important] [correctness] the new directory branch in `_worktree_print()` (`b"" if at.is_dir()`, which the intent's Approach names) has no test.

tests/test_train.py:3445: the new directory branch in `_worktree_print()` (`b"" if at.is_dir()`, which the intent's Approach names) has no test. No new test makes an untracked directory, so without the branch `read_bytes()` would raise, the print would be None, the refusal would read as `eject`, and these tests would still pass. In `test_the_worktree_print_reads_untracked_files_and_never_runs`, run `git init` on a nested directory in `tree` with a file in it, before `first = now()`. `now()` then asserts the print isn't None.

Evidence: tests/test_train.py:3445
Class: test review, round 1
Disposition: fixed
By: test

## F3. [nit] [correctness] the name `..._and_never_runs` reads as "never executes"; say the change's `runs/` is left out, for example `..._reads_untracked_files_but_not_runs`

tests/test_train.py:3445: the name `..._and_never_runs` reads as "never executes"; say the change's `runs/` is left out, for example `..._reads_untracked_files_but_not_runs`

Evidence: tests/test_train.py:3445
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test
