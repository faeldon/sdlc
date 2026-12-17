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

## F1. [nit] [correctness] `test_retro_commit_never_opens_the_memo` greps the function's source for `git_memo`, so it would miss an indirect open.

tests/test_retro.py:7327: `test_retro_commit_never_opens_the_memo` greps the function's source for `git_memo`, so it would miss an indirect open. A check that `_GIT_MEMO is None` while `cmd_retro_commit` runs would be sturdier.

Evidence: tests/test_retro.py:7327
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F2. [nit] [correctness] `GIT_PER_CHANGE = 42` equals the measured count exactly.

tests/test_retro.py:7298: `GIT_PER_CHANGE = 42` equals the measured count exactly. A comment saying that is deliberate would help.

Evidence: tests/test_retro.py:7298
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F3. [nit] [correctness] two existing pins were edited, though R4 said "unedited".

tests/test_bugs.py:764: two existing pins were edited, though R4 said "unedited". Both edits are needed for the additive keys.

Evidence: tests/test_bugs.py:764
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F4. [nit] [context] docs:`docs/REFERENCE.md`:1502–1527 {docs S low}: the `bugs` paragraph now packs many figures into one block, and a short list would read more easily.

docs:`docs/REFERENCE.md`:1502–1527 {docs S low}: the `bugs` paragraph now packs many figures into one block, and a short list would read more easily.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
