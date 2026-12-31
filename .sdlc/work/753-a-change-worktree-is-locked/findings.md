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

## F1. [important] [correctness] Some damaged register copies still crash readers, though the change says any damaged copy is read as no copy.

scripts/register_github.py:225: Some damaged register copies still crash readers, though the change says any damaged copy is read as no copy. `_whole()` checks only `number`, `labels`, and that each comment is a dict, but `view()` also reads `comment["id"]` (`_marked()` and the notes branch), sorts comments by `created` and `id` in `_comment_order()`, and calls `.replace` on `body`. Fix: also check each comment's `id` (int or None), `created` (str or None) and `body` (str or None), or catch the readers' KeyError/TypeError and treat it as no copy. Failure scenario: A cached holder has a member's `sdlc:retired:` or `sdlc:notes:` comment with no `id`, or one comment whose `created` is an int beside another's str. `_whole()` passes it, then `view()` raises KeyError or TypeError and `closing.fix_trailers()` stops the close, the same failure 753 set out to remove.

Evidence: scripts/register_github.py:225
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] `_checked_out()`'s advice puts `tree.as_posix()` into `git worktree unlock …` unquoted, so the command breaks when pasted for a clone path with a space in it

scripts/sdlc.py:3716: `_checked_out()`'s advice puts `tree.as_posix()` into `git worktree unlock …` unquoted, so the command breaks when pasted for a clone path with a space in it

Evidence: scripts/sdlc.py:3716
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F3. [nit] [correctness] `subprocess.run(["rm", "-rf", …])` where `shutil.rmtree` would do the same without an outside command

tests/test_worktree_lock.py:145: `subprocess.run(["rm", "-rf", …])` where `shutil.rmtree` would do the same without an outside command

Evidence: tests/test_worktree_lock.py:145
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F4. [nit] [contract] match the lock against the reason for this change (`lock.startswith(f"{sdlc.WORKTREE_LOCK} {c.name}:")` or `== sdlc.lock_reason(...)`), not the bare prefix, so a hand-set lock that happens to start with `sdlc change` is never released

scripts/closing.py:2142: match the lock against the reason for this change (`lock.startswith(f"{sdlc.WORKTREE_LOCK} {c.name}:")` or `== sdlc.lock_reason(...)`), not the bare prefix, so a hand-set lock that happens to start with `sdlc change` is never released

Evidence: scripts/closing.py:2142
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F5. [nit] [context] the lock paragraph runs long and sits inside the `cleanupPeriodDays` caveat; a short sentence break would read better.

docs/REFERENCE.md:1368: the lock paragraph runs long and sits inside the `cleanupPeriodDays` caveat; a short sentence break would read better.

Evidence: docs/REFERENCE.md:1368
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [correctness] `_checked_out()`'s advice puts `tree.as_posix()` into `git worktree unlock …` unquoted, so the command breaks when pasted for a clone path with a space in it

scripts/sdlc.py:3717: `_checked_out()`'s advice puts `tree.as_posix()` into `git worktree unlock …` unquoted, so the command breaks when pasted for a clone path with a space in it

Evidence: scripts/sdlc.py:3717
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F7. [nit] [correctness] `subprocess.run(["rm", "-rf", …])` where `shutil.rmtree` would do the same without an outside command

tests/test_worktree_lock.py:149: `subprocess.run(["rm", "-rf", …])` where `shutil.rmtree` would do the same without an outside command

Evidence: tests/test_worktree_lock.py:149
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code
