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

## F1. [nit] [correctness] `_and_chain` calls `text.split()[0]` on every part.

plugins/factory/scripts/evidence.py:1270: `_and_chain` calls `text.split()[0]` on every part. It would raise if `_split()` ever returned an empty part. `_split` probably never does, but `.split()[:1]` would be safer on a judge that must not raise

Evidence: plugins/factory/scripts/evidence.py:1270
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] In the loop's `if not inside and _reads_a_file(command)` branch, a read-file citation is refused with the never-ran words and no finding.

plugins/factory/scripts/evidence.py:1527: In the loop's `if not inside and _reads_a_file(command)` branch, a read-file citation is refused with the never-ran words and no finding. That matches R2, but a short comment saying it is also a `read-cited` cause would help readers

Evidence: plugins/factory/scripts/evidence.py:1527
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] the `inside` and `alike` cases rely on the spec's wording of the shapes.

tests/test_evidence_record.py: the `inside` and `alike` cases rely on the spec's wording of the shapes. A table-driven check that `NEVER_RAN_SHAPES` is the order the judge tests them in would pin it more tightly.

Evidence: tests/test_evidence_record.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] `docs/REFERENCE.md`:2050: the REFERENCE.md `never_ran` text lists the shapes `inside`, `pipe`, `chain`, `cd`, `alike`, `unseen` and `other`, in the same order as `NEVER_RAN_SHAPES` plus `other`.

`docs/REFERENCE.md`:2050: the REFERENCE.md `never_ran` text lists the shapes `inside`, `pipe`, `chain`, `cd`, `alike`, `unseen` and `other`, in the same order as `NEVER_RAN_SHAPES` plus `other`. A reader may not see `other` is a bucket and not a recorded shape. The paragraph already says "a name it doesn't know", so this is only a wording nit.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
