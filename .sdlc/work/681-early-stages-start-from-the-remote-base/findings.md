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

Skill evals: ran, 5 of 5; passed on rerun: ship-open-finding; run: .sdlc/reports/cases-2026-12-30-1
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] `cmd_base` now sets `behind` after `trunk_refusal()`.

scripts/sdlc.py:8571: `cmd_base` now sets `behind` after `trunk_refusal()`. A trunk refusal therefore reports `behind: None` where it used to report the count. The key is still there and nothing reads it on that path, so I'd leave it.

Evidence: scripts/sdlc.py:8571
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the `LEFT` cases each assert only that `why` is non-empty, not what it says, so a wrong reason would still pass

tests/test_base_pull.py:193: the `LEFT` cases each assert only that `why` is non-empty, not what it says, so a wrong reason would still pass

Evidence: tests/test_base_pull.py:193
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [important] [context] The new *Starting from the remote's base* paragraph leaves out a case the intent's Outcome and `closing.py` build in.

docs/REFERENCE.md:337: The new *Starting from the remote's base* paragraph leaves out a case the intent's Outcome and `closing.py` build in. In the plugin's own repo, a pull that would bring new `RUNNING_CODE` paths (`scripts/`, `guide/`, `templates/`, `hooks/`, `.claude-plugin/`, `plugins/factory/`) under the running process leaves the base unmoved. It reports `state: left` with a hand `command`. A host reader can't tell why `left` appears there, or that the base wasn't moved. Edit: after "and `new --base` naming another branch", add "and, in the plugin's own repo, a pull that would change code the running process loads, which it leaves to the printed hand command".

Evidence: docs/REFERENCE.md:337
Class: docs review, round 1
Disposition: fixed
By: docs

## F4. [nit] [context] not edited.

docs/CONTRIBUTING.md: not edited. I found no mention of the pull and no stale line. A line under *When a change lands* would only be a pointer, so it is optional.

Evidence: docs/CONTRIBUTING.md
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F5. [nit] [context] "681:" is wedged mid-sentence, and the line is now very long.

plugins/factory/README.md:2076: "681:" is wedged mid-sentence, and the line is now very long. The sentence would read better with the number moved into parentheses or dropped.

Evidence: plugins/factory/README.md:2076
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [context] The paragraph is dense.

skills/ship/SKILL.md:71: The paragraph is dense. The new `pull` sentence is correct but hard to scan.

Evidence: skills/ship/SKILL.md:71
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [context] not edited, and I found no mention of the pull and no stale line.

docs/CONTRIBUTING.md:0: not edited, and I found no mention of the pull and no stale line. A line under *When a change lands* would only be a pointer, so it is optional.

Evidence: docs/CONTRIBUTING.md:0
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
