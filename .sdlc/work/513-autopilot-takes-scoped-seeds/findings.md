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

## F1. [nit] [correctness] `begin_ranking()` also refuses when the file holds a ranking and no `--ranking` is passed, and no candidate needs one.

plugins/factory/scripts/autopilot.py:194: `begin_ranking()` also refuses when the file holds a ranking and no `--ranking` is passed, and no candidate needs one. The spec's R10 doesn't list this refusal. It is safe, because the skill writes the file empty in that case, and the refusal says how to fix it. Mention it in R10's text or the README so the extra refusal isn't a surprise.

Evidence: plugins/factory/scripts/autopilot.py:194
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] A bullet or prose line that starts with a seed id followed by a dash is read as a ranking line, and the "has no number" problem rejects it.

plugins/factory/scripts/autopilot.py:109: A bullet or prose line that starts with a seed id followed by a dash is read as a ranking line, and the "has no number" problem rejects it. That is safe, because it fails closed with a fix. A heading or fenced example is skipped, but a prose sentence that starts with an id is not.

Evidence: plugins/factory/scripts/autopilot.py:109
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] The `lines` list drops any line that has a problem, so `lines` and `problems` disagree about what was read.

plugins/factory/scripts/autopilot.py:128: The `lines` list drops any line that has a problem, so `lines` and `problems` disagree about what was read. This is harmless today, because a ranking with problems is never used.

Evidence: plugins/factory/scripts/autopilot.py:128
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [contract] the `shown` ranking block is uncapped and sits before `Bounds:`, so a long ranking can push the bounds and guards past the dialog's 40-line cut

plugins/factory/scripts/autopilot.py:2161: the `shown` ranking block is uncapped and sits before `Bounds:`, so a long ranking can push the bounds and guards past the dialog's 40-line cut

Evidence: plugins/factory/scripts/autopilot.py:2161
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F5. [nit] [contract] `SHA_RE` uses `$`, which also matches before a trailing newline.

plugins/factory/scripts/autopilot.py:476: `SHA_RE` uses `$`, which also matches before a trailing newline. It is harmless, because the hash comparison that follows fails; `\Z` or `fullmatch` would state the intent exactly

Evidence: plugins/factory/scripts/autopilot.py:476
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F6. [nit] [context] the sentence "A seed whose `Issue:` line names a public issue only when `--seeds` names it…" now follows the ranking sentences.

plugins/factory/README.md:1476: the sentence "A seed whose `Issue:` line names a public issue only when `--seeds` names it…" now follows the ranking sentences. Its subject is easy to misread as part of the ranking. Starting a new paragraph or sentence there would help.

Evidence: plugins/factory/README.md:1476
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
