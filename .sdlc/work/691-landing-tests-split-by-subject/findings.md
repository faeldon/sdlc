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

## F1. [nit] [correctness] the comment says `IMPACTS` is "pinned by `tests/test_train.py`".

plugins/factory/scripts/factory.py:13171: the comment says `IMPACTS` is "pinned by `tests/test_train.py`". `test_train.py` still holds that pin, so it is true; no change needed.

Evidence: plugins/factory/scripts/factory.py:13171
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] "test_land.py only empties a cache of it" is accurate, because `test_land.py:255` still does that.

tests/round_gate.py:76: "test_land.py only empties a cache of it" is accurate, because `test_land.py:255` still does that. It is fine as it is.

Evidence: tests/round_gate.py:76
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] `DIRECTION.md` still quotes the old 10,328-line figure for `test_train.py`.

`DIRECTION.md` still quotes the old 10,328-line figure for `test_train.py`. The builder left it on purpose as a dated figure.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [contract] `GIT_PUSH` still misses an index, call or keyword as the git call's first argument (`_git(c["main"], "push", …)`); match the call with `ast`, or accept any expression up to the first `"push"` argument

tests/test_skills.py:934: `GIT_PUSH` still misses an index, call or keyword as the git call's first argument (`_git(c["main"], "push", …)`); match the call with `ast`, or accept any expression up to the first `"push"` argument

Evidence: tests/test_skills.py:934
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F5. [nit] [contract] the comment still says `IMPACTS` is pinned by `tests/test_train.py`; name the file that pins it now

plugins/factory/scripts/factory.py:13171: the comment still says `IMPACTS` is pinned by `tests/test_train.py`; name the file that pins it now

Evidence: plugins/factory/scripts/factory.py:13171
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F6. [nit] [correctness] it calls the move's proof script a "`checks.md` check", but `checks.md` holds only the line-count check.

.sdlc/work/691-landing-tests-split-by-subject/build/round-1.md: it calls the move's proof script a "`checks.md` check", but `checks.md` holds only the line-count check. The proof is `/tmp/691/proof.py`, outside the repo, which is what the intent's Approach allows. Its first runs failed and its last printed `PROOF PASSES` (evidence record, lines ~2175 and ~2206). The report should say "shown in its report, not kept".

Evidence: .sdlc/work/691-landing-tests-split-by-subject/build/round-1.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [nit] [correctness] it is at 2,584 of the 2,600-line limit, so the next test added to it needs a new file.

tests/test_land_checks.py: it is at 2,584 of the 2,600-line limit, so the next test added to it needs a new file. The `checks.md` size check will fail then, which is the intended signal.

Evidence: tests/test_land_checks.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F8. [nit] [context] "`tests/test_train*.py` but `test_train_lifecycle.py`" reads awkwardly.

docs/CONTRIBUTING.md:127: "`tests/test_train*.py` but `test_train_lifecycle.py`" reads awkwardly. It is accurate, but naming the six files, as `tests/in_process.py` does, would be easier to scan.

Evidence: docs/CONTRIBUTING.md:127
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F9. [nit] [context] the list of the landing's test files leaves out `test_land_pr.py` and `test_land_direct_train.py`.

docs/CONTRIBUTING.md:128: the list of the landing's test files leaves out `test_land_pr.py` and `test_land_direct_train.py`. They exist, so I assume they were already outside the in-process and trigger lists. I didn't check, so tell me if they were inside them before.

Evidence: docs/CONTRIBUTING.md:128
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F10. [nit] [correctness] the three 733 land tests and their `_round` helper sit at the end of `test_land.py`, away from the stray-patch and amend tests they extend in `test_land_base.py`.

tests/test_land.py:1973: the three 733 land tests and their `_round` helper sit at the end of `test_land.py`, away from the stray-patch and amend tests they extend in `test_land_base.py`. `land-1.md` already suggests moving them. Moving them would put `test_land_base.py` at about 2,614 lines, over the 2,600 limit, so leaving them is defensible.

Evidence: tests/test_land.py:1973
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F11. [nit] [correctness] this file now defines `_round(tree, k, writes, end)`, and `tests/factory_helpers.py:229` has a different `_round(root, n, **verdicts)`.

tests/test_land.py:1973: this file now defines `_round(tree, k, writes, end)`, and `tests/factory_helpers.py:229` has a different `_round(root, n, **verdicts)`. The two aren't imported together, so nothing breaks.

Evidence: tests/test_land.py:1973
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F12. [nit] [contract] the comment still says `IMPACTS` is pinned by `tests/test_train.py`; name the file that pins it now

plugins/factory/scripts/factory.py:13182: the comment still says `IMPACTS` is pinned by `tests/test_train.py`; name the file that pins it now

Evidence: plugins/factory/scripts/factory.py:13182
Class: security review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: security

## F13. [nit] [correctness] the three 733 tests that extend the patch-round and amend tests were appended to `tests/test_land.py`, where they sit apart from their neighbours in `tests/test_land_base.py` (2,505 lines, so about 109 more fit under 2,600)

tests/test_land.py:2021: the three 733 tests that extend the patch-round and amend tests were appended to `tests/test_land.py`, where they sit apart from their neighbours in `tests/test_land_base.py` (2,505 lines, so about 109 more fit under 2,600)

Evidence: tests/test_land.py:2021
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F14. [nit] [context] "`tests/test_train*.py` but `test_train_lifecycle.py`" reads awkwardly; naming the six files, as `tests/in_process.py` does, would be clearer.

docs/CONTRIBUTING.md:128: "`tests/test_train*.py` but `test_train_lifecycle.py`" reads awkwardly; naming the six files, as `tests/in_process.py` does, would be clearer.

Evidence: docs/CONTRIBUTING.md:128
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
