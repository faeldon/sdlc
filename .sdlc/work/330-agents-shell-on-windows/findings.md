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

## F1. [nit] [correctness] `_claude()`'s docstring still says it returns "the Bash calls it ran" and "whatever a session runs with its `Bash`", but `session_calls()` now returns `PowerShell` calls too; say "shell calls" and "its shell"

plugins/factory/scripts/factory.py:7086: `_claude()`'s docstring still says it returns "the Bash calls it ran" and "whatever a session runs with its `Bash`", but `session_calls()` now returns `PowerShell` calls too; say "shell calls" and "its shell"

Evidence: plugins/factory/scripts/factory.py:7086
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `SHELL_TOOLS` is defined here and again in `plugins/factory/scripts/evidence.py:858`, and `retro.TOOL_CALL_RE` spells the names a third time, with no test holding them together; one assertion that the three agree would stop a later edit changing only one

scripts/metrics.py:235: `SHELL_TOOLS` is defined here and again in `plugins/factory/scripts/evidence.py:858`, and `retro.TOOL_CALL_RE` spells the names a third time, with no test holding them together; one assertion that the three agree would stop a later edit changing only one

Evidence: scripts/metrics.py:235
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] the seed gate's preview calls `build_preview()` without `note=`, so on Windows a build approved from a register id shows no shell line in its question.

plugins/factory/scripts/factory.py:9671: the seed gate's preview calls `build_preview()` without `note=`, so on Windows a build approved from a register id shows no shell line in its question. R8 names only `start --for build`, so this meets the spec. I haven't checked whether the seed path shows `start`'s warnings before its first builder run, which would settle whether it matters

Evidence: plugins/factory/scripts/factory.py:9671
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [correctness] R8's test uses only a short preview, so it would still pass if the note went in before the 40-line cut, which would drop it from a long upgraded preview; call `build_preview(..., note=SHELL_UNKNOWN)` with a spec over `PREVIEW_LINES` and assert the last line is the note

tests/test_factory_agent.py:1634: R8's test uses only a short preview, so it would still pass if the note went in before the 40-line cut, which would drop it from a long upgraded preview; call `build_preview(..., note=SHELL_UNKNOWN)` with a spec over `PREVIEW_LINES` and assert the last line is the note

Evidence: tests/test_factory_agent.py:1634
Class: test review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: test

## F5. [nit] [correctness] the docstring says background runs are counted, but no `PowerShell` call in the test runs in the background and `bg` is never asserted, though R6 names `bg=`

tests/test_metrics.py:1792: the docstring says background runs are counted, but no `PowerShell` call in the test runs in the background and `bg` is never asserted, though R6 names `bg=`

Evidence: tests/test_metrics.py:1792
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [correctness] `"the Bash tool" not in text` reads the unjoined prose, so the phrase would pass if it wrapped across two lines; join and squeeze whitespace first

tests/test_skills.py:1521: `"the Bash tool" not in text` reads the unjoined prose, so the phrase would pass if it wrapped across two lines; join and squeeze whitespace first

Evidence: tests/test_skills.py:1521
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [nit] [correctness] nothing asserts R9's bullet that `EVIDENCE_NOTE` names both `Bash` and `PowerShell`

tests/test_skills.py:1514: nothing asserts R9's bullet that `EVIDENCE_NOTE` names both `Bash` and `PowerShell`

Evidence: tests/test_skills.py:1514
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F8. [nit] [correctness] the `PowerShell:factory.py:check` trailer is written but never asserted, so R7's `factory.py` half is not checked

tests/test_surface.py:217: the `PowerShell:factory.py:check` trailer is written but never asserted, so R7's `factory.py` half is not checked

Evidence: tests/test_surface.py:217
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F9. [nit] [context] the new sentence covers which shells the agents list and how calls are read and counted, but not that `start --for build` on Windows warns it can't tell which shell a session will get.

plugins/factory/README.md:437: the new sentence covers which shells the agents list and how calls are read and counted, but not that `start --for build` on Windows warns it can't tell which shell a session will get. The warning explains itself where it appears, so this is optional.

Evidence: plugins/factory/README.md:437
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F10. [nit] [correctness] the paragraph says twice that Git for Windows' `sh` runs the commands you configure.

README.md:42: the paragraph says twice that Git for Windows' `sh` runs the commands you configure. Drop the first clause, "whose `sh` runs the commands you configure", and keep the sentence that follows

Evidence: README.md:42
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F11. [nit] [context] "whose `sh` runs the commands you configure" and, two lines on, "the commands you configure still run through Git for Windows' `sh` either way" say the same thing twice.

README.md:42: "whose `sh` runs the commands you configure" and, two lines on, "the commands you configure still run through Git for Windows' `sh` either way" say the same thing twice. Keep one; narrowing the sentences as above would also fix this.

Evidence: README.md:42
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F12. [nit] [context] the rewrap left a short line followed by "as UTF-8, …".

docs/REFERENCE.md:127: the rewrap left a short line followed by "as UTF-8, …". Reflow the end of the paragraph.

Evidence: docs/REFERENCE.md:127
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
