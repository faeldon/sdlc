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

## F1. [nit] [correctness] tests/remote_gate.py:~485: `carry_times` ignores the exit codes of `hash-object` and `update-index`.

tests/remote_gate.py:~485: `carry_times` ignores the exit codes of `hash-object` and `update-index`. If `update-index` fails, the times are silently left out. That falls back to the size split, which the intent allows. A `tests` or `robustness` check that the file really landed in the index would catch a regression, but `test_the_scratch_commit_carries_the_times` already covers the normal path.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] tests/remote_gate.py:~517: `keep_times` merges every time ever seen and never prunes files that have been deleted.

tests/remote_gate.py:~517: `keep_times` merges every time ever seen and never prunes files that have been deleted. The file grows slowly, and `split()` ignores names that aren't in the suite.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] `read_times()` keeps `inf` from JSON `Infinity`, which can make `split()`'s weights NaN; filter with `math.isfinite`

tests/remote_gate.py:222: `read_times()` keeps `inf` from JSON `Infinity`, which can make `split()`'s weights NaN; filter with `math.isfinite`

Evidence: tests/remote_gate.py:222
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [correctness] the "slow" case monkeypatches `log_times` to raise `Fallback`, so it never exercises the real `gh` timeout path in `keep_times`

tests/test_remote_gate.py: the "slow" case monkeypatches `log_times` to raise `Fallback`, so it never exercises the real `gh` timeout path in `keep_times`

Evidence: tests/test_remote_gate.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [correctness] tests/remote_gate.py:`carry_times`: its swallow-on-failure branches (a `hash-object` or `update-index` failure) have no test

tests/remote_gate.py:`carry_times`: its swallow-on-failure branches (a `hash-object` or `update-index` failure) have no test

Evidence: reviews/round-1/test.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [context] docs/CONTRIBUTING.md:~175: the new sentence is long.

docs/CONTRIBUTING.md:~175: the new sentence is long. Moving the times mechanism into its own short paragraph would read easier.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [important] [correctness] `shard()` prints a `remote-gate-time` line for every file it ran, including on a bisect run (`ids` set).

tests/remote_gate.py:333: `shard()` prints a `remote-gate-time` line for every file it ran, including on a bisect run (`ids` set). That run executes only the named failing tests, so each file's time is a fraction of its real one. `keep_times` then overwrites the kept time with it ("each file's newest"). The next gate would weigh a slow file as nearly free and split badly until a full run re-measures it. The landing resolution kept this on purpose ("A bisect run with ids still reports its times"), but I found no test of it. Fix: print no time lines when `ids` is non-empty. Add a test that a shard run with `Failed:` ids prints none and a normal run still prints them.

Evidence: tests/remote_gate.py:333
Class: code review, landing round 1
Disposition: fixed
By: code

## F8. [nit] [correctness] `shard()` rebuilds the `light` set that `shard_command` already computed from the same `runner_changed` call.

tests/remote_gate.py:323: `shard()` rebuilds the `light` set that `shard_command` already computed from the same `runner_changed` call. Have `shard_command` return it, or share a helper.

Evidence: tests/remote_gate.py:323
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F9. [nit] [correctness] the `-o junit_family=xunit1` and `--junitxml` pair is needed for the `file` attribute.

tests/remote_gate.py:329: the `-o junit_family=xunit1` and `--junitxml` pair is needed for the `file` attribute. A one-line comment would say so.

Evidence: tests/remote_gate.py:329
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F10. [nit] [correctness] no test covers a run with `Failed:` ids and the per-file time lines together, which is what the landing merge combined.

tests/test_remote_gate.py:1134: no test covers a run with `Failed:` ids and the per-file time lines together, which is what the landing merge combined. The 572 test stubs pytest's run and so never reaches `junit_times`, and the real-pytest time test has no ids

Evidence: tests/test_remote_gate.py:1134
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F11. [nit] [correctness] the "slow" case stubs `log_times` to raise `Fallback`, so it never exercises the real `gh` timeout path in `keep_times`

tests/test_remote_gate.py: the "slow" case stubs `log_times` to raise `Fallback`, so it never exercises the real `gh` timeout path in `keep_times`

Evidence: tests/test_remote_gate.py
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F12. [nit] [context] docs/CONTRIBUTING.md:~186: it doesn't say that a file the round leaves out of the run is never timed, so such a file always weighs its size.

docs/CONTRIBUTING.md:~186: it doesn't say that a file the round leaves out of the run is never timed, so such a file always weighs its size. This is `shard()`'s behaviour, and the docstring already says it.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
