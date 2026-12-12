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

## F1. [important] [correctness] R5's "that why is never in `never`" has no test that would fail without it.

tests/test_surface.py: R5's "that why is never in `never`" has no test that would fail without it. Adding `IDLE_CALLER_WHY` to `_retire()`'s `never` tuple would leave every test green, because `never` only filters on the current window's state. Where R5 expects `mark-spec` to be named, the newest window is `SKILLS`, so it isn't idle there. Where the newest window is idle, the test only asserts the command is not named. Extend `test_an_idle_window_is_passed_over_in_the_retire_walk` with a third repo, `_windows(root, (SKILLS, TOOLS), (SKILLS, TOOLS), (SKILLS, TOOLS), (SHIP_RAN, TOOLS))`, and assert `"sdlc.py:mark-spec" in names and windows == 4`.

Evidence: tests/test_surface.py
Class: test review, round 1
Disposition: fixed
By: test

## F2. [nit] [correctness] no test covers the spec's edge of a command run by both `batch.md` and a `SKILL.md`, which should still be measured through the `inside` site

tests/test_surface.py:497: no test covers the spec's edge of a command run by both `batch.md` and a `SKILL.md`, which should still be measured through the `inside` site

Evidence: tests/test_surface.py:497
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [correctness] R6's test has only one idle reader; one idle reader plus one outside-only reader would pin that the idle why wins over `UNSEEN_READ_WHY`

tests/test_surface.py:549: R6's test has only one idle reader; one idle reader plus one outside-only reader would pin that the idle why wins over `UNSEEN_READ_WHY`

Evidence: tests/test_surface.py:549
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [important] [context] it says a command nothing called is `unused` "only when a skill that records its calls, one that runs in a change's sessions, ran in the window and didn't call it", which reads as any such skill.

docs/REFERENCE.md:1529: it says a command nothing called is `unused` "only when a skill that records its calls, one that runs in a change's sessions, ran in the window and didn't call it", which reads as any such skill. In the code (`_states()`, `measured()`), only one of the command's own callers counts. For example, with only `/sdlc:ship` run, `mark-spec` is `unmeasured`, although ship records its calls and didn't call it. Edit to: "A command nothing called is `unused` only when one of its own callers that records its calls, a skill that runs in a change's sessions and whose bash runs the command, ran in the window; when none of them ran it is `unmeasured` (`no skill that records its calls ran`), and in a window whose changes carry no `Sdlc-Skill` line, where no one can tell whether one ran, `no change recorded it`."

Evidence: docs/REFERENCE.md:1529
Class: docs review, round 1
Disposition: fixed
By: docs

## F5. [nit] [correctness] the replaced sentence left a short wrapped line ("whose changes carry no") in the middle of the paragraph, so reflow it

docs/REFERENCE.md:1533: the replaced sentence left a short wrapped line ("whose changes carry no") in the middle of the paragraph, so reflow it

Evidence: docs/REFERENCE.md:1533
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code
