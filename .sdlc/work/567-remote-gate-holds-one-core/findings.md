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

## F1. [nit] [correctness] `_held_run()` takes `land` only to skip the `ran_on`/`unseen` reads.

`plugins/factory/scripts/factory.py:6690`: `_held_run()` takes `land` only to skip the `ran_on`/`unseen` reads. Every caller passes the same value the gate step already holds, so it is harmless.

Evidence: plugins/factory/scripts/factory.py:6690
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] when the fallback's gate wait expires after a remote 75, the retry reruns the remote and spends mirror minutes again.

`plugins/factory/scripts/factory.py:6958`: when the fallback's gate wait expires after a remote 75, the retry reruns the remote and spends mirror minutes again. The spec says this (R8, "the park's retry runs the whole gate again"), but the park message doesn't mention it.

Evidence: plugins/factory/scripts/factory.py:6958
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] if `round_remote` is set but `_round_command()` sent the round back to `check`, nothing in the output says the remote was skipped.

plugins/factory/scripts/factory.py:6914: if `round_remote` is set but `_round_command()` sent the round back to `check`, nothing in the output says the remote was skipped. Only `why` says the round fell back. One phrase in `why` would make that easier to diagnose.

Evidence: plugins/factory/scripts/factory.py:6914
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [context] "falls back to the local round gate" now happens in the factory, not in `check.sh --round --remote`.

docs/CONTRIBUTING.md:426: "falls back to the local round gate" now happens in the factory, not in `check.sh --round --remote`. By hand it exits 75 and you run `./check.sh --round` yourself. The line is still true of the whole flow, and the *Round gate off this machine* section says the rest.

Evidence: docs/CONTRIBUTING.md:426
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the `remote-gate` sentence breaks the line wrapping after it.

plugins/factory/README.md:604: the `remote-gate` sentence breaks the line wrapping after it.

Evidence: plugins/factory/README.md:604
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [correctness] `_held_run()` takes `land` only to skip the `ran_on`/`unseen` reads; the gate step already holds that value.

`plugins/factory/scripts/factory.py:6970`: `_held_run()` takes `land` only to skip the `ran_on`/`unseen` reads; the gate step already holds that value. Harmless.

Evidence: plugins/factory/scripts/factory.py:6970
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F7. [nit] [correctness] when the fallback's slot wait expires after a remote 75, the park's retry runs the remote again and spends mirror minutes.

`plugins/factory/scripts/factory.py:7109`: when the fallback's slot wait expires after a remote 75, the park's retry runs the remote again and spends mirror minutes. The spec accepts this (R8), but the park message doesn't say so.

Evidence: plugins/factory/scripts/factory.py:7109
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F8. [nit] [contract] a fallback's `Worktree:` is taken before the remote run, not before the run that decided the attempt.

plugins/factory/scripts/factory.py:7139: a fallback's `Worktree:` is taken before the remote run, not before the run that decided the attempt. Take `ran_on`/`unseen` from `runs[-1]` so the record names the tree that was tested

Evidence: plugins/factory/scripts/factory.py:7139
Class: security review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: security

## F9. [nit] [context] docs/REFERENCE.md:~752: the new `round_remote` paragraph leaves a short run-on line break before "round gate passed on the tree that lands".

docs/REFERENCE.md:~752: the new `round_remote` paragraph leaves a short run-on line break before "round gate passed on the tree that lands". The text reads correctly, but a re-wrap would tidy it.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
