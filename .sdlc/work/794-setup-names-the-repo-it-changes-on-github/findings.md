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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-31-5
Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] [correctness] This diff takes `AttributeError` out of `pull()`'s `except (ValueError, KeyError, TypeError, AttributeError):`, and the spec doesn't ask for that.

scripts/trackers/github.py:788: [correctness] This diff takes `AttributeError` out of `pull()`'s `except (ValueError, KeyError, TypeError, AttributeError):`, and the spec doesn't ask for that. `pull()` isn't part of this change. The evidence record shows how it happened (`build/round-1.evidence.md`, Call 19). The builder had added `AttributeError` to `_allows()` and then dropped it again with a global `s.replace("except (ValueError, KeyError, TypeError, AttributeError):", …)`. That replace also matched `pull()`'s handler, which already had `AttributeError` before this change. Since then, a reply with an unexpected shape crashes `/sdlc:review-pr`'s read with a traceback instead of returning `{why}`. Two examples: an `author` that is a string (`(pr.get("author") or {}).get(...)`), or a null `state` (`pr["state"].lower()`). Fix: put `AttributeError` back in `pull()`'s except tuple, so the change's diff to `github.py` touches only `ALLOWS_QUERY`, `proposal()`/`_allows()`, `allow_auto_merge()` and the module docstring.

Evidence: scripts/trackers/github.py:788
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] `pull()` now crashes on a malformed reply from GitHub where it used to return `{why}`.

scripts/trackers/github.py:788: `pull()` now crashes on a malformed reply from GitHub where it used to return `{why}`. The diff took `AttributeError` out of the except tuple, which has nothing to do with this change. `pr["state"].lower()` and `(pr.get("author") or {}).get(...)` still raise `AttributeError` when `state` or `author` is not the expected type. Fix: put `AttributeError` back in the except tuple. Failure scenario: `gh pr view` returns JSON whose `author` is a string, or whose `state` is null or a number. `pull()` raises an uncaught AttributeError, so `/sdlc:review-pr` and `checkout` fail with a traceback instead of "couldn't read pull request N".

Evidence: scripts/trackers/github.py:788
Class: code review, round 1
Disposition: wrong
Reason: the same fault as C1
By: code

## F3. [nit] [correctness] the reflowed Step 2 line (`your yes`, `<repo>` its `auto_merge.repo`, when …) runs well past the file's wrap width.

skills/setup/drafts.md:98: the reflowed Step 2 line (`your yes`, `<repo>` its `auto_merge.repo`, when …) runs well past the file's wrap width. The rest of the paragraph is wrapped at about 100 columns, so rewrap it.

Evidence: skills/setup/drafts.md:98
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F4. [nit] [correctness] "turn it on in `<repo>` … after `setup-commit`" followed by "whether or not `setup-commit` ran" reads as two orders for one step.

skills/setup/drafts.md:286: "turn it on in `<repo>` … after `setup-commit`" followed by "whether or not `setup-commit` ran" reads as two orders for one step. Saying "after `setup-commit` when it ran" would remove the doubt the change set out to settle.

Evidence: skills/setup/drafts.md:286
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F5. [nit] [correctness] the diff drops `AttributeError` from `pull()`'s `except` with no requirement asking for it, so a malformed reply (say a string `author`) raises instead of returning `{why}`; put it back

scripts/trackers/github.py:788: the diff drops `AttributeError` from `pull()`'s `except` with no requirement asking for it, so a malformed reply (say a string `author`) raises instead of returning `{why}`; put it back

Evidence: scripts/trackers/github.py:788
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F6. [nit] [correctness] the Step 2 `pr_defaults` line now runs well past the file's wrap width, because the new wording was appended to the line

skills/setup/drafts.md:97: the Step 2 `pr_defaults` line now runs well past the file's wrap width, because the new wording was appended to the line

Evidence: skills/setup/drafts.md:97
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F7. [nit] [correctness] `AttributeError` is dropped from the `except` of `proposal(ref)`, a change no requirement names; revert it or say why

scripts/trackers/github.py:785: `AttributeError` is dropped from the `except` of `proposal(ref)`, a change no requirement names; revert it or say why

Evidence: scripts/trackers/github.py:785
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F8. [nit] [context] the `turned on in <repo> with your yes` edit left one very long line, where the rest of the file wraps at about 100 columns.

skills/setup/drafts.md:97: the `turned on in <repo> with your yes` edit left one very long line, where the rest of the file wraps at about 100 columns.

Evidence: skills/setup/drafts.md:97
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F9. [nit] [context] the line `settings gh reads … allow-auto-merge --repo <owner/name>` runs past the wrap width of its neighbours.

docs/REFERENCE.md:708: the line `settings gh reads … allow-auto-merge --repo <owner/name>` runs past the wrap width of its neighbours.

Evidence: docs/REFERENCE.md:708
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F10. [nit] [correctness] the reflowed Step 2 line (`your yes`, `<repo>` its `auto_merge.repo`, when …) is 142 columns, well past the paragraph's wrap of about 100.

skills/setup/drafts.md:98: the reflowed Step 2 line (`your yes`, `<repo>` its `auto_merge.repo`, when …) is 142 columns, well past the paragraph's wrap of about 100. Rewrap it.

Evidence: skills/setup/drafts.md:98
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F11. [nit] [correctness] the Step 2 `pr_defaults` line still runs well past the file's wrap width, because the new wording was appended to the line

skills/setup/drafts.md:97: the Step 2 `pr_defaults` line still runs well past the file's wrap width, because the new wording was appended to the line

Evidence: skills/setup/drafts.md:97
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F12. [nit] [context] the line starting `your yes`, `<repo>` its `auto_merge.repo`…` is still about 142 columns, while the rest of the file wraps at about 100.

skills/setup/drafts.md:98: the line starting `your yes`, `<repo>` its `auto_merge.repo`…` is still about 142 columns, while the rest of the file wraps at about 100. This is the same problem as in round 1, now on line 98 after the rework.

Evidence: skills/setup/drafts.md:98
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F13. [nit] [context] the line `settings gh reads … allow-auto-merge --repo <owner/name>` is 99–100 columns, at the edge of its neighbours' width.

docs/REFERENCE.md:708: the line `settings gh reads … allow-auto-merge --repo <owner/name>` is 99–100 columns, at the edge of its neighbours' width. This is mild, and probably not worth an edit.

Evidence: docs/REFERENCE.md:708
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F14. [nit] [correctness] the Step 2 `pr_defaults` line, which this change reflowed, now runs past 100 columns, unlike the lines around it.

skills/setup/drafts.md:97: the Step 2 `pr_defaults` line, which this change reflowed, now runs past 100 columns, unlike the lines around it. The wrap could be redone.

Evidence: skills/setup/drafts.md:97
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F15. [nit] [correctness] the Step 2 `pr_defaults` line runs well past the file's wrap width

skills/setup/drafts.md:97: the Step 2 `pr_defaults` line runs well past the file's wrap width

Evidence: skills/setup/drafts.md:97
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F16. [nit] [context] the edited line runs well past the file's wrap width (`<repo>` its `auto_merge.repo`, when `auto_merge.offer` isn't null, …) and should be re-wrapped

skills/setup/drafts.md:97: the edited line runs well past the file's wrap width (`<repo>` its `auto_merge.repo`, when `auto_merge.offer` isn't null, …) and should be re-wrapped

Evidence: skills/setup/drafts.md:97
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
