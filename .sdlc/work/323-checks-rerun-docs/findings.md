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

## F1. [important] [correctness] "the landing reruns it through `factory.py accept`, before its commit and again as stacked" is not always true.

guide/process.md:292: "the landing reruns it through `factory.py accept`, before its commit and again as stacked" is not always true. `_land_readiness()` (`plugins/factory/scripts/landing.py`, around line 1729) asks for `accept` before the commit only when `_accept_state() != "PASS"`. So checks the build's `precheck` already passed on the change as it stands run again only as stacked, as the land skill's Step 3, the factory README and REFERENCE.md all say. Qualify the clause, for example "the landing reruns it through `factory.py accept`, before its commit (unless the build already passed it on the change as it stands) and again as stacked on the changes landing ahead of it". That keeps the phrase `checks.md` greps for. Then run `sdlc.py record` again.

Evidence: guide/process.md:292
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] the `checks.md` entry has the same unconditional "before its commit and again as stacked".

docs/FEATURES.md:166: the `checks.md` entry has the same unconditional "before its commit and again as stacked". Qualify it the same way: before its commit only when the build's `precheck` hasn't already passed it on the change as it stands, and always again as stacked.

Evidence: docs/FEATURES.md:166
Class: code review, round 1
Disposition: fixed
By: code

## F3. [pre-existing] [correctness] "The landing reruns every one from the checkout root before it commits (… `factory.py accept` for a factory change)" also leaves out that a factory landing skips the pre-commit run for checks `precheck` already passed, and that it runs them again as stacked.

templates/checks.md:4: "The landing reruns every one from the checkout root before it commits (… `factory.py accept` for a factory change)" also leaves out that a factory landing skips the pre-commit run for checks `precheck` already passed, and that it runs them again as stacked.

Evidence: templates/checks.md:4
Class: code review, round 1
Disposition: recorded
By: code

## F4. [nit] [correctness] the "fullest form" still says "its undone notes carried or dropped", but `land_question()` says "its undone notes carried, filed as bugs or dropped" when an undone note is a bug; use the longer wording

plugins/factory/skills/land/SKILL.md:146: the "fullest form" still says "its undone notes carried or dropped", but `land_question()` says "its undone notes carried, filed as bugs or dropped" when an undone note is a bug; use the longer wording

Evidence: plugins/factory/skills/land/SKILL.md:146
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F5. [important] [correctness] the "fullest" question still says "its undone notes carried or dropped", but `land_question()` words it "its undone notes carried, filed as bugs or dropped" when an undone note is a bug.

plugins/factory/skills/land/SKILL.md:146: the "fullest" question still says "its undone notes carried or dropped", but `land_question()` words it "its undone notes carried, filed as bugs or dropped" when an undone note is a bug. The intent's Outcome says the fullest question reads as `land_question()` words it today.

Evidence: plugins/factory/skills/land/SKILL.md:146
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F6. [important] [context] the new text says that for a factory change "the landing reruns it through `factory.py accept`, before its commit and again as stacked".

guide/process.md:292: the new text says that for a factory change "the landing reruns it through `factory.py accept`, before its commit and again as stacked". The run before the commit happens only for checks the build's `precheck` hasn't already passed on the build as it stands (`plugins/factory/skills/land/SKILL.md` Step 3; `plugins/factory/README.md:166`; `docs/REFERENCE.md:1012`). A precheck pass is run again only as stacked. Edit to: "and for a factory change the landing reruns it through `factory.py accept`, before its commit (unless the build's `precheck` already passed it on the build as it stands) and again as stacked on the changes landing ahead of it". This keeps the phrase the change's own acceptance check greps for. Then run `sdlc.py record` again.

Evidence: guide/process.md:292
Class: docs review, round 1
Disposition: fixed
By: docs

## F7. [important] [context] the `checks.md` entry says "the factory landing reruns through `factory.py accept`, before its commit and again as stacked", with the same omission.

docs/FEATURES.md:166: the `checks.md` entry says "the factory landing reruns through `factory.py accept`, before its commit and again as stacked", with the same omission. Edit to: "and the factory landing reruns through `factory.py accept`, before its commit (unless the build's `precheck` already passed it on the build as it stands) and again as stacked".

Evidence: docs/FEATURES.md:166
Class: docs review, round 1
Disposition: fixed
By: docs

## F8. [pre-existing] [context] the note says the landing reruns every check before it commits, including through `factory.py accept` for a factory change.

templates/checks.md:4: the note says the landing reruns every check before it commits, including through `factory.py accept` for a factory change. A factory landing doesn't rerun, before the commit, a check that `precheck` already passed on the build as it stands.

Evidence: templates/checks.md:4
Class: docs review, round 1
Disposition: recorded
By: docs

## F9. [pre-existing] [context] the "fullest form" of the question says "its undone notes carried or dropped".

plugins/factory/skills/land/SKILL.md:146: the "fullest form" of the question says "its undone notes carried or dropped". When a batch has a proposed bug, `land_question()` says "its undone notes carried, filed as bugs or dropped". This also falls short of the intent's outcome that the copy reads as `land_question()` words it, and it is a few words in a line this change already edits.

Evidence: plugins/factory/skills/land/SKILL.md:146
Class: docs review, round 1
Disposition: recorded
By: docs

## F10. [nit] [context] the new sentence about `_run_setup()` and `shots()` now comes just before "Its environment is `child_env(jobs)`", so "Its" can read as referring to `shots()`.

plugins/factory/scripts/factory.py:5671: the new sentence about `_run_setup()` and `shots()` now comes just before "Its environment is `child_env(jobs)`", so "Its" can read as referring to `shots()`. "A check's environment is" would avoid that.

Evidence: plugins/factory/scripts/factory.py:5671
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F11. [nit] [correctness] "again once the train moves the change onto those landing ahead of it" is narrower than what the train does, since a change with nothing ahead of it is also moved, and its checks rerun, when the base branch has moved; end the sentence at "once the train moves the change", as `docs/FEATURES.md` does

guide/process.md:294: "again once the train moves the change onto those landing ahead of it" is narrower than what the train does, since a change with nothing ahead of it is also moved, and its checks rerun, when the base branch has moved; end the sentence at "once the train moves the change", as `docs/FEATURES.md` does

Evidence: guide/process.md:294
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code
