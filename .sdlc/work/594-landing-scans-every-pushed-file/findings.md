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

## F1. [nit] [correctness] the edit left the `commands.bisect_check` sentence as one over-long line, joined to the end of the previous paragraph's wrap.

docs/REFERENCE.md:815: the edit left the `commands.bisect_check` sentence as one over-long line, joined to the end of the previous paragraph's wrap. Re-wrap it.

Evidence: docs/REFERENCE.md:815
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [correctness] `leak_lines()` stays as a thin wrapper.

plugins/factory/scripts/train.py:1379: `leak_lines()` stays as a thin wrapper. Its only other caller is `_train_gate` (`train.py:977`), which uses it as a boolean. Fine, but `leak_scan` is the real API now.

Evidence: plugins/factory/scripts/train.py:1379
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F3. [nit] [contract] `pushed_leaks()` returns [] when `merge-base` or `diff` fails, so the scan fails open; return a sentinel hit so the gate goes red

plugins/factory/scripts/train.py:1419: `pushed_leaks()` returns [] when `merge-base` or `diff` fails, so the scan fails open; return a sentinel hit so the gate goes red

Evidence: plugins/factory/scripts/train.py:1419
Class: security review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: security

## F4. [nit] [contract] read each pushed file's committed content (`git cat-file blob HEAD:<path>`) rather than the working tree, so symlinks are checked by their target text and a dirty tree can't hide a hit

plugins/factory/scripts/train.py:1430: read each pushed file's committed content (`git cat-file blob HEAD:<path>`) rather than the working tree, so symlinks are checked by their target text and a dirty tree can't hide a hit

Evidence: plugins/factory/scripts/train.py:1430
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: M
Value: med
By: security

## F5. [nit] [contract] also match the terms against each pushed path, not only its lines

plugins/factory/scripts/train.py:1430: also match the terms against each pushed path, not only its lines

Evidence: plugins/factory/scripts/train.py:1430
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F6. [nit] [contract] the rewrapped `commands.bisect_check` line now runs well past the doc's wrap width

docs/REFERENCE.md:815: the rewrapped `commands.bisect_check` line now runs well past the doc's wrap width

Evidence: docs/REFERENCE.md:815
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F7. [nit] [correctness] the test has no case for a file that isn't UTF-8 text or one deleted by the change, both of which `pushed_leaks()` skips on purpose

tests/test_train.py:5458: the test has no case for a file that isn't UTF-8 text or one deleted by the change, both of which `pushed_leaks()` skips on purpose

Evidence: tests/test_train.py:5458
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F8. [nit] [correctness] there is no case for a term in a file of a lower change in a stacked train

tests/test_train.py:5458: there is no case for a term in a file of a lower change in a stacked train

Evidence: tests/test_train.py:5458
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F9. [important] [context] the edit left the `commands.bisect_check` sentence on one very long line (about 150 characters).

docs/REFERENCE.md:815: the edit left the `commands.bisect_check` sentence on one very long line (about 150 characters). The rest of the paragraph wraps at about 100. Re-wrap it so `` `commands.bisect_check`, when you set it beside `check`, narrows a factory landing train's bisect: when the tip's `check` is red, each prefix below it that the reuse `` is split across lines like its neighbours.

Evidence: docs/REFERENCE.md:815
Class: docs review, round 1
Disposition: fixed
By: docs

## F10. [nit] [context] "every tracked file the landing adds or changes outside them for a term" is hard to read.

docs/REFERENCE.md:812: "every tracked file the landing adds or changes outside them for a term" is hard to read. Something like "and for a term in each tracked file the landing adds or changes outside them" is clearer.

Evidence: docs/REFERENCE.md:812
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F11. [nit] [correctness] `leak_lines()` is still a thin wrapper over `leak_scan()`.

plugins/factory/scripts/train.py:1379: `leak_lines()` is still a thin wrapper over `leak_scan()`. Its other caller, `_train_gate` (around line 977), uses it as a boolean. That is fine, but `leak_scan` is the real API now.

Evidence: plugins/factory/scripts/train.py:1379
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code
