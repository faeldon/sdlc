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

## F1. [important] [correctness] A relanded change can keep the signals of the train that first committed it.

plugins/factory/scripts/landing.py:4929: A relanded change can keep the signals of the train that first committed it. `_relanded_by_person()` rewrites `signals=` only when the old commit says `by=auto` or `by=autopilot` and the new train is the person's. A change first committed by a person's train, ejected, and then taken again by a new person's train keeps the old train's reading. So does a change taken again by an autopilot train. REFERENCE.md says a relanded change has the field rewritten. Fix: rewrite `signals=` from the new train's entry whenever the change is relanded, whatever the old `by=` was, or narrow what the docs promise. Failure scenario: Person train A commits 008 with `signals=finding`, and 008 is ejected. Its finding is settled, and person train B lands 008 with no signal. The regex finds `by=person` in the commit, nothing is rewritten, and history still says `signals=finding`, so the retrospective counts a signal the landing never raised.

Evidence: plugins/factory/scripts/landing.py:4929
Class: code review, round 1
Disposition: wrong
Reason: R6 says the field is "never rewritten where `by=` isn't", and the spec's edge cases keep the earlier line for a change relanded by `auto`. The code does what the spec asks. REFERENCE.md's new line ("has it rewritten with its `by=`") promises the same, so code and docs agree. Whether a person's second train should rewrite a person's first reading is a question for the spec.
By: code

## F2. [important] [correctness] A person's train can record signal kinds from an older landing question than the one the person said yes to.

plugins/factory/scripts/train.py:1264: A person's train can record signal kinds from an older landing question than the one the person said yes to. For `--by person`, `begin_signals()` takes the `kinds` of any entry in `LAND_SHOWN`'s `changes`, and `write_shown()` keeps entries from earlier questions while their change is still open. It never checks that the change was in the last question's `batch`, or that the entry's `asked` time matches that question. Fix: read `kinds` only for a change in `shown["batch"]` whose entry was asked at `shown["asked"]`, and otherwise record `SIGNALS_NO_RECORD`. Failure scenario: Change 008 is shown with `finding,checks`. A later question is asked over 009 alone, and 008's old entry is kept. The person then begins a train over 008 and 009, and 008's commit says `signals=finding,checks` from a reading the yes never covered, when it should say `unknown`.

Evidence: plugins/factory/scripts/train.py:1264
Class: code review, round 1
Disposition: wrong
Reason: R2 names the change's `LAND_SHOWN` entry as the source. It lists the five cases that come out unrecorded, and "not in the last batch" isn't one of them. `checks_unshown()` and `cases_unseen()` already read entries kept from earlier questions the same way. Only `--way direct` checks `shown["batch"]`. So the code follows the spec and the existing rule. The scenario needs a person's train to include a change the last question didn't ask about, and then the landing itself is the larger gap, not the field.
By: code

## F3. [important] [correctness] The limits on git calls for a driven train's readings and steps go up, though the change's stated outcome is to lower them so the reads can't creep back.

tests/test_train_gate.py:2041: The limits on git calls for a driven train's readings and steps go up, though the change's stated outcome is to lower them so the reads can't creep back. `READING_GIT_BOUND` rises from 255 to 267 and `STEP_GIT_BOUND` from 171 to 187, and the comments record measured counts (254 and 170) above the earlier 242 and 156. Only `TRAIN_GIT_BOUND` in tests/test_train.py goes down. Fix: find out why the readings and the landing step now make more git calls, then remove the extra calls or set each bound to the new count, not to the count plus headroom. Failure scenario: A later change adds up to 13 git calls to the readings, or 17 to a landing step. The gate still passes, which is the creep the intent says the lowered bounds would stop.

Evidence: tests/test_train_gate.py:2041
Class: code review, round 1
Disposition: wrong
Reason: R15 sets these two bounds to "the measured figure plus their comments' margins, wherever the figure falls", and only `TRAIN_GIT_BOUND` to its exact count. I measured the base commit: 254 reading calls and 170 step calls, the same as with the change. So the change adds no git calls here, and the builder applied R15's rule as written. One thing is real: the new comments say "with 817's cuts", but the cuts don't reach these paths. That's a wording nit, not a defect.
By: code

## F4. [nit] [correctness] `--signals` given without `--begin` is silently ignored.

plugins/factory/scripts/train.py:850: `--signals` given without `--begin` is silently ignored. `--way` in the same situation is refused ("--way goes with --begin alone"), so a mistyped call gets no warning. Refusing it the same way would match.

Evidence: plugins/factory/scripts/train.py:850
Class: code review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: code

## F5. [nit] [correctness] when kinds were raised but no kind or pair clears anything, the line says `removed in turn, clearing nothing`.

scripts/retro.py:4568: when kinds were raised but no kind or pair clears anything, the line says `removed in turn, clearing nothing`. R10's format never names that wording, and no test renders it. One assertion in `test_the_landing_signals_line_says_when_none_were_raised` would pin it.

Evidence: scripts/retro.py:4568
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F6. [nit] [correctness] `begin_signals()` by `person` takes `kinds` from whatever question last asked the change.

plugins/factory/scripts/train.py:1251: `begin_signals()` by `person` takes `kinds` from whatever question last asked the change. If a later question about a clear batch wrote nothing, the entry could be older than the yes being given. `checks_unshown()` has the same weakness today, so this is within the spec, but it is worth knowing when reading the new figures.

Evidence: plugins/factory/scripts/train.py:1251
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F7. [nit] [contract] `SIGNALS_UNREAD_RE` would be narrower if it matched only the four fixed whys (built from `SIGNALS_WHYS`), so it could never remove an author's paragraph that starts with the same words

plugins/factory/scripts/landing.py:3146: `SIGNALS_UNREAD_RE` would be narrower if it matched only the four fixed whys (built from `SIGNALS_WHYS`), so it could never remove an author's paragraph that starts with the same words

Evidence: plugins/factory/scripts/landing.py:3146
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F8. [nit] [correctness] the check greps a multi-word phrase as one line of a prose file, which a rewrap breaks; grep a short token such as `last field` instead

.sdlc/work/817-a-landing-records-what-made-it-ask/checks.md:22: the check greps a multi-word phrase as one line of a prose file, which a rewrap breaks; grep a short token such as `last field` instead

Evidence: .sdlc/work/817-a-landing-records-what-made-it-ask/checks.md:22
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F9. [nit] [correctness] the two bounds that rose (267 and 187) no longer guard the dropped reads; drive one step through `change_entry`, or state in the comment that only `TRAIN_GIT_BOUND` guards them

tests/test_train_gate.py:1: the two bounds that rose (267 and 187) no longer guard the dropped reads; drive one step through `change_entry`, or state in the comment that only `TRAIN_GIT_BOUND` guards them

Evidence: tests/test_train_gate.py:1
Class: test review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: test

## F10. [nit] [context] the `signals` sentence has one very long line, from `clearing`'s clause running past the wrap width used around it.

docs/REFERENCE.md:3449: the `signals` sentence has one very long line, from `clearing`'s clause running past the wrap width used around it. Re-wrapping it would match the paragraph.

Evidence: docs/REFERENCE.md:3449
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
