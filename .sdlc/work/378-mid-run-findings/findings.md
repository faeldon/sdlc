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

## F1. [important] [correctness] `land_signals()` adds `open` ("decisions still open or assumed in decisions.md") for any open ledger line, so an unread finding is reported as an open or assumed decision.

plugins/factory/scripts/landing.py:1142: `land_signals()` adds `open` ("decisions still open or assumed in decisions.md") for any open ledger line, so an unread finding is reported as an open or assumed decision. The question has no such decision to show, and R7 says a finding is neither. Count only `blocking`, `default` and `look` lines for `open`. If an unread finding should still make the landing ask (autopilot holds on one, so I'd keep that), add it with its own wording, such as `a finding no person has read: D<n>`. Add a landing test for it, which fails on today's code.

Evidence: plugins/factory/scripts/landing.py:1142
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] `escalation_lines()` loops over every ledger line that isn't settled or superseded, and a finding reads as `current`.

plugins/factory/scripts/landing.py:720: `escalation_lines()` loops over every ledger line that isn't settled or superseded, and a finding reads as `current`. On an ESCALATE change, the landing therefore lists `D<n>: not cleared` (or `decided: seen`) as if the finding were one of the approver's reasons. Skip `d["kind"] == "finding"` there, correct the docstring ("each blocking or default line"), and add a test with an ESCALATE ledger holding an open finding.

Evidence: plugins/factory/scripts/landing.py:720
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] reviewers are told a `- FINDING:` reaches the person at once, but `raised_findings()` reads only `reviews/round-*/`, so one written in a landing review (`reviews/land-<n>/`) is silently dropped.

plugins/factory/agents/reviewer-code.md:138: reviewers are told a `- FINDING:` reaches the person at once, but `raised_findings()` reads only `reviews/round-*/`, so one written in a landing review (`reviews/land-<n>/`) is silently dropped. Read those too, or say so in the agent files.

Evidence: plugins/factory/agents/reviewer-code.md:138
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [correctness] `amend_spec()` stops at the first blank line after the last item, so a last requirement whose sub-bullets are separated by a blank line would be split by the new item.

plugins/factory/scripts/factory.py:2720: `amend_spec()` stops at the first blank line after the last item, so a last requirement whose sub-bullets are separated by a blank line would be split by the new item.

Evidence: plugins/factory/scripts/factory.py:2720
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [nit] [contract] `cmd_tell` reports the change and id but not the words it recorded; printing them lets the supervisor show the person the exact line, which would catch a swapped `runs/tell.md`

plugins/factory/scripts/factory.py:443: `cmd_tell` reports the change and id but not the words it recorded; printing them lets the supervisor show the person the exact line, which would catch a swapped `runs/tell.md`

Evidence: plugins/factory/scripts/factory.py:443
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F6. [important] [correctness] `test_an_open_finding_stops_nothing` passes with the finding code disabled (I replaced `raised_findings` with `lambda folder: []` and it passed), so it can't prove R7; assert after `decisions` that the ledger holds an open `finding` D1, or that `verdicts`' `findings` lists D1, at both the `review` and the `approve` readings.

tests/test_factory_loop.py: `test_an_open_finding_stops_nothing` passes with the finding code disabled (I replaced `raised_findings` with `lambda folder: []` and it passed), so it can't prove R7; assert after `decisions` that the ledger holds an open `finding` D1, or that `verdicts`' `findings` lists D1, at both the `review` and the `approve` readings.

Evidence: tests/test_factory_loop.py
Class: test review, round 1
Disposition: fixed
By: test

## F7. [important] [correctness] R4 has no test for the marker on a held command; `cmd_command_run()` adds it back with `**session_marker()` after `child_env()` strips it, per-command holds are the default, and no test fails if that is removed (an agent's Bash call could then run `tell`).

tests/test_machine.py: R4 has no test for the marker on a held command; `cmd_command_run()` adds it back with `**session_marker()` after `child_env()` strips it, per-command holds are the default, and no test fails if that is removed (an agent's Bash call could then run `tell`). Add a `_command_run` case with `AGENT_SESSION_ENV` set that writes the variable to a file and asserts it is `1`.

Evidence: tests/test_machine.py
Class: test review, round 1
Disposition: fixed
By: test

## F8. [nit] [correctness] no test covers `autonomy_counts` skipping a finding; without the skip it is counted as a look, so add a finding line to the ledger in tests/test_retro.py's mark test

scripts/factory_records.py:1014: no test covers `autonomy_counts` skipping a finding; without the skip it is counted as a look, so add a finding line to the ledger in tests/test_retro.py's mark test

Evidence: scripts/factory_records.py:1014
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F9. [nit] [correctness] `test_tell_ticks_an_open_finding_and_refuses_any_other_line` says the tick is under a person's-write row but never asserts it; check that `person_chain()` is true from the text before to the text after `tell --to D2`

tests/test_factory_decisions.py: `test_tell_ticks_an_open_finding_and_refuses_any_other_line` says the tick is under a person's-write row but never asserts it; check that `person_chain()` is true from the text before to the text after `tell --to D2`

Evidence: tests/test_factory_decisions.py
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F10. [nit] [correctness] no test fails if `person_chain()` drops its `change == folder.name` filter, which R3 names ("for this change")

tests/test_factory_edits.py: no test fails if `person_chain()` drops its `change == folder.name` filter, which R3 names ("for this change")

Evidence: tests/test_factory_edits.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F11. [nit] [correctness] nothing covers `build_step` holding a reading whose `next` is `amend` with `AUTOPILOT_AMENDS`

tests/test_autopilot.py: nothing covers `build_step` holding a reading whose `next` is `amend` with `AUTOPILOT_AMENDS`

Evidence: tests/test_autopilot.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F12. [pre-existing] [correctness] `test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]` and `[host2-told2]` fail when `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set in the shell running the tests, as in an agent session.

tests/test_machine.py:2414: `test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]` and `[host2-told2]` fail when `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set in the shell running the tests, as in an agent session. The test doesn't clear them first.

Evidence: tests/test_machine.py:2414
Class: behaviour review, round 1
Disposition: recorded
By: behaviour

## F13. [important] [context] the board paragraph lists what puts a card in **Needs you** (a stop or blocking decision at `build`, an ESCALATE with something uncleared, a landing that stopped, a spec waiting on approval), and open findings aren't in it.

docs/REFERENCE.md:915: the board paragraph lists what puts a card in **Needs you** (a stop or blocking decision at `build`, an ESCALATE with something uncleared, a landing that stopped, a spec waiting on approval), and open findings aren't in it. `needs_of()` now adds `read finding D<n>` at `build`, stopped or not, and at `test`, READY included. So a READY change with an open finding sits in Needs you, although line 908 puts a READY change under **Ready**. Edit: add to the list "an open finding at `build` or `test` (`read finding D<n>`), a READY change's included, which is then in Needs you rather than Ready until the person ticks it".

Evidence: docs/REFERENCE.md:915
Class: docs review, round 1
Disposition: fixed
By: docs

## F14. [nit] [context] the `/sdlc-factory:decide NNN` step is said to show "while it holds a decision, a default or a look".

docs/REFERENCE.md:894: the `/sdlc-factory:decide NNN` step is said to show "while it holds a decision, a default or a look". It now shows for a finding alone too; line 898 says so, but this condition should include it.

Evidence: docs/REFERENCE.md:894
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: docs

## F15. [nit] [context] it says the arbiter may write a `- FINDING:` line.

docs/REFERENCE.md:2087: it says the arbiter may write a `- FINDING:` line. `verified.md` is read, but `arbiter.md` never tells the arbiter to write one, and `plugins/factory/README.md:703` lists `verified.md` without saying who. Drop "or the arbiter", or say that only its reply would be read.

Evidence: docs/REFERENCE.md:2087
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F16. [nit] [context] the `/sdlc-factory:decide` bullet lists decisions, defaults and looks as what it asks, and leaves out open findings.

plugins/factory/README.md:131: the `/sdlc-factory:decide` bullet lists decisions, defaults and looks as what it asks, and leaves out open findings. The finding section below does say it.

Evidence: plugins/factory/README.md:131
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F17. [pre-existing] [correctness] `test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]` and `[host2-told2]` fail when `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set in the shell running the tests, as in an agent session.

tests/test_machine.py:2425: `test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]` and `[host2-told2]` fail when `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set in the shell running the tests, as in an agent session. The test doesn't clear them first. Both pass with the two variables unset.

Evidence: tests/test_machine.py:2425
Class: behaviour review, round 2
Disposition: recorded
By: behaviour

## F18. [important] [context] the list of what stops a batch passing itself names "an open or assumed decision", but no findings.

plugins/factory/README.md:209: the list of what stops a batch passing itself names "an open or assumed decision", but no findings. The rework took open findings out of that signal (R7: a finding isn't a decision) and gave them their own, `a finding no person has read: D<n>` (kind `finding` in `land_signals()`). So a batch whose only signal is an unread finding now asks, for a reason the list doesn't give. Edit: after "an open or assumed decision," add "a finding no person has read,".

Evidence: plugins/factory/README.md:209
Class: docs review, round 2
Disposition: fixed
By: docs

## F19. [nit] [contract] the edited line runs past the paragraph's wrap width.

plugins/factory/README.md:210: the edited line runs past the paragraph's wrap width. Rewrap it to match the lines around it.

Evidence: plugins/factory/README.md:210
Class: security review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security
