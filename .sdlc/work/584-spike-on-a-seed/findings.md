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

## F1. [nit] [correctness] `_spike_question()` writes the `shown` hash before it knows the preview will be displayed.

plugins/factory/scripts/factory.py:14000: `_spike_question()` writes the `shown` hash before it knows the preview will be displayed. That is harmless, because `--end` compares the hash to the current `findings.md`. A line in the docstring saying so would save the next reader the check.

Evidence: plugins/factory/scripts/factory.py:14000
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `_spike_row()` puts the last 200 characters of the `sdlc.py` output into `why` when `branch-figures` fails.

plugins/factory/scripts/factory.py:14190: `_spike_row()` puts the last 200 characters of the `sdlc.py` output into `why` when `branch-figures` fails. R12 says a row holds names and numbers only. That text could carry a path or a stack-trace fragment. A fixed phrase such as "branch-figures failed" would keep the row clean.

Evidence: plugins/factory/scripts/factory.py:14190
Class: code review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: code

## F3. [nit] [contract] rebuild the branch and worktree from the seed id rather than reading them back from `state.json`

plugins/factory/scripts/factory.py:14347: rebuild the branch and worktree from the seed id rather than reading them back from `state.json`

Evidence: plugins/factory/scripts/factory.py:14347
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F4. [nit] [contract] the no-path check leaves out `why`, the one free-text field in the row

tests/test_factory_spike.py:561: the no-path check leaves out `why`, the one free-text field in the row

Evidence: tests/test_factory_spike.py:561
Class: security review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: security

## F5. [nit] [context] the new sentence leaves the next line (`numbering never counts.

docs/REFERENCE.md:1141: the new sentence leaves the next line (`numbering never counts. sdlc.py status lists…`) well past the file's ~100-column wrap. Reflow it.

Evidence: docs/REFERENCE.md:1141
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [context] AGENTS.md:~356: this change reflows the whole skills-that-write bullet, not just the added `spike`.

AGENTS.md:~356: this change reflows the whole skills-that-write bullet, not just the added `spike`. The diff is noisy, but the content is correct.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [correctness] `_spike_row()` puts the last 200 characters of `branch-figures`' output into a row's `why` when it fails.

plugins/factory/scripts/factory.py: `_spike_row()` puts the last 200 characters of `branch-figures`' output into a row's `why` when it fails. That could carry a path or part of a stack trace, though R12 says a row holds names and numbers only. A fixed phrase would keep the row clean. This repeats the round-1 nit.

Evidence: plugins/factory/scripts/factory.py
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F8. [nit] [context] AGENTS.md:~356: the whole skills-that-write bullet is reflowed, not only the added `spike`.

AGENTS.md:~356: the whole skills-that-write bullet is reflowed, not only the added `spike`. The content is correct, but the diff is noisy.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
