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

## F1. [important] [correctness] R2's second rule, that a `Popen` child empties the memo again once it has ended, has code but no test or check that would fail without it.

tests/test_git_reads.py:215: R2's second rule, that a `Popen` child empties the memo again once it has ended, has code but no test or check that would fail without it. The AST walk only asks that each function call `_git_forget()` somewhere. From reading it, deleting the after-end calls (`run_probe`'s `finally` at `landing.py:1049`, `_run_group`'s last call at `landing.py:3799`, and the calls after `_stop(proc)` in `_serve` and `shots`) would leave it green. R5 covers only `_run_one`, which uses `subprocess.run`. Extend the walk so every function that calls `subprocess.Popen` has a `_git_forget` call after the `Popen`, not just before it. Also require one after `_stop(proc)` in `shots`, which ends the server but never calls `Popen` itself. Check that the test fails with each of those calls removed.

Evidence: tests/test_git_reads.py:215
Class: code review, round 1
Disposition: fixed
By: code

## F2. [pre-existing] [correctness] `test_a_sessions_bash_timeouts_make_room_for_the_wait` reads `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` from the surrounding environment, so it fails inside an agent session that has raised them.

tests/test_machine.py:2413: `test_a_sessions_bash_timeouts_make_room_for_the_wait` reads `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` from the surrounding environment, so it fails inside an agent session that has raised them. It should clear both itself.

Evidence: tests/test_machine.py:2413
Class: code review, round 1
Disposition: recorded
By: code

## F3. [nit] [correctness] the sleep check only asks for one `_git_forget()` anywhere in the function.

tests/test_git_reads.py:234: the sleep check only asks for one `_git_forget()` anywhere in the function. `machine_slots()` sleeps four times, so three of its calls could be dropped unnoticed. Require the call as the statement right after each `time.sleep`

Evidence: tests/test_git_reads.py:234
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F4. [nit] [contract] the AST check accepts `_git_forget()` anywhere in a function that starts a child; checking that it comes before the `subprocess.run`/`Popen` call would match R2's "before it starts"

tests/test_git_reads.py:216: the AST check accepts `_git_forget()` anywhere in a function that starts a child; checking that it comes before the `subprocess.run`/`Popen` call would match R2's "before it starts"

Evidence: tests/test_git_reads.py:216
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F5. [important] [correctness] R2's second sentence (a `Popen` child empties the memo again once it has ended) has no test that would fail without it.

tests/test_git_reads.py:215: R2's second sentence (a `Popen` child empties the memo again once it has ended) has no test that would fail without it. The AST walk passes if a function calls `_git_forget()` anywhere. Deleting the trailing call in `landing._run_group()`, the `finally` in `run_probe()`, or the calls after `_stop(proc)` in `_serve()` and `shots()` leaves it green. Add a test that stands in for `subprocess.Popen` so a `keep` read is made, and `HEAD` then moved, while the child "runs" under an open memo. It should assert that the read after `_run_group()` and `run_probe()` returns git's new tip, with `_serve()`/`shots()` covered the same way or by an AST rule that a forget follows the child's end.

Evidence: tests/test_git_reads.py:215
Class: test review, round 1
Disposition: fixed
By: test

## F6. [important] [correctness] R6 says the parent's memo is restored and emptied on the way out, "an exception included", and no test takes the exception path.

tests/test_git_reads.py:263: R6 says the parent's memo is restored and emptied on the way out, "an exception included", and no test takes the exception path. Moving the restore in `tests/in_process.py`'s `_as_a_child()` out of its `finally` would pass. Add a case where the stood-in `main()` moves `HEAD` and raises, then assert `factory._GIT_MEMO is parent and parent == {}`.

Evidence: tests/test_git_reads.py:263
Class: test review, round 1
Disposition: fixed
By: test

## F7. [nit] [correctness] the sleep check is per function, so removing three of the four `_git_forget()` calls in `machine_slots()` still passes; require a forget right after each `time.sleep` in its own block

tests/test_git_reads.py:251: the sleep check is per function, so removing three of the four `_git_forget()` calls in `machine_slots()` still passes; require a forget right after each `time.sleep` in its own block

Evidence: tests/test_git_reads.py:251
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F8. [nit] [correctness] the child-process check ignores order, so a forget placed only after `subprocess.run` in `run_step()` or `_claude()` passes, though R2 says before it starts; compare line numbers

tests/test_git_reads.py:215: the child-process check ignores order, so a forget placed only after `subprocess.run` in `run_step()` or `_claude()` passes, though R2 says before it starts; compare line numbers

Evidence: tests/test_git_reads.py:215
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F9. [nit] [context] "with the caches a fresh process starts empty emptied and everything put back after" leaves out one exception.

docs/CONTRIBUTING.md:105: "with the caches a fresh process starts empty emptied and everything put back after" leaves out one exception. A step now also starts with no git memo, and the test process's memo comes back emptied, not as it was. The docstring of `_as_a_child()` in `tests/in_process.py` says so, so nobody is misled for long. If you want it here, add "(the git memo comes back emptied)" after "put back after"

Evidence: docs/CONTRIBUTING.md:105
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
