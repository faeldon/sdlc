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

Skill evals: ran, 2 of 2; run: .sdlc/reports/cases-2026-12-12-1

## F1. [nit] [correctness] nothing tests D2's branch, an open change at `stage: dropped` scoring `dropped` rather than `done`.

scripts/retro.py:664: nothing tests D2's branch, an open change at `stage: dropped` scoring `dropped` rather than `done`. `_open_change` in the follow-through tests only writes `stage: build`, so lines 664 and 667 could lose their stage filters and, as far as I can read the fixtures, those tests would still pass. Add a fixture with a `stage: dropped` change that names a proposal.

Evidence: scripts/retro.py:664
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [correctness] only goals join indented continuation lines, so a hand-wrapped `- I<n>.` title is cut at its first line in `direction.intents` and in the `same_title` comparison.

scripts/sdlc.py:8694: only goals join indented continuation lines, so a hand-wrapped `- I<n>.` title is cut at its first line in `direction.intents` and in the `same_title` comparison. Join the lines for `intent` as well.

Evidence: scripts/sdlc.py:8694
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] the new proposed-intent paragraph was inserted before the existing "Note `docs.project.fields`…" sentences, so those notes about `config` now read as part of the `I<n>` case.

skills/intent/SKILL.md:72: the new proposed-intent paragraph was inserted before the existing "Note `docs.project.fields`…" sentences, so those notes about `config` now read as part of the `I<n>` case. Start them on their own paragraph.

Evidence: skills/intent/SKILL.md:72
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [important] [correctness] R5's "first verdict that holds" order has no test, because no id in the fixture meets two verdicts.

tests/test_retro.py:3416: R5's "first verdict that holds" order has no test, because no id in the fixture meets two verdicts. Swapping the `if by` and `elif gave_up` branches in `_intent_follow()`, or checking the doc's Dropped, Revised or vanished state first, would pass. Add an `I` id named by both a closed or open change and a dropped one (expect `done` with the built change), and one a closed change names that the current doc strikes `Dropped` or no longer holds (expect `done`).

Evidence: tests/test_retro.py:3416
Class: test review, round 1
Disposition: fixed
By: test

## F5. [important] [correctness] an open change at `stage: dropped` that names a proposal (D2, plan *As built*) has no test, since `_open_change` always writes `stage: build`.

tests/test_retro.py:3403: an open change at `stage: dropped` that names a proposal (D2, plan *As built*) has no test, since `_open_change` always writes `stage: build`. Removing the `r["stage"] != "dropped"` filter and the matching `dropped` line in `_intent_follow()` passes every test. Add an open change at `stage: dropped` with `proposed:`, and assert `dropped` with that change.

Evidence: tests/test_retro.py:3403
Class: test review, round 1
Disposition: fixed
By: test

## F6. [important] [correctness] R8 scores a doc that has `I` lines but no `## Proposed intents` heading, and no follow-through test has such a doc.

tests/test_retro.py:3484: R8 scores a doc that has `I` lines but no `## Proposed intents` heading, and no follow-through test has such a doc. Reducing the condition to the heading check alone would pass. Add a `then` of `"# Direction\n\n- I1. Keep drafts\n"` and assert one row and no "intent titles" line in `missing`.

Evidence: tests/test_retro.py:3484
Class: test review, round 1
Disposition: fixed
By: test

## F7. [important] [correctness] R9's `intents <d> of <n>` wording is never asserted; the only report test expects `intents unread`, so a report that always printed `intents unread` would pass.

tests/test_retro.py:3525: R9's `intents <d> of <n>` wording is never asserted; the only report test expects `intents unread`, so a report that always printed `intents unread` would pass. Add a report case whose last retrospective recorded proposals, and assert `intents 1 of 2` (or its figures) in the Value text.

Evidence: tests/test_retro.py:3525
Class: test review, round 1
Disposition: fixed
By: test

## F8. [important] [correctness] R12 requires this test to fail if the skill drops the stop, but it asserts only the condition, `an `I<n>` id that isn't open there`.

tests/test_skills.py:2793: R12 requires this test to fail if the skill drops the stop, but it asserts only the condition, `an `I<n>` id that isn't open there`. Deleting "name it and stop" from `skills/intent/SKILL.md` passes. Assert the stop's own words in the same sentence.

Evidence: tests/test_skills.py:2793
Class: test review, round 1
Disposition: fixed
By: test

## F9. [nit] [correctness] no case has a change that both names a proposal and shares its title, so dropping the `not in c.get("proposed", [])` filter on `same_title` would pass

tests/test_retro.py:3444: no case has a change that both names a proposal and shares its title, so dropping the `not in c.get("proposed", [])` filter on `same_title` would pass

Evidence: tests/test_retro.py:3444
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F10. [important] [context] it says each proposed intent title is carried, never silently gone, "until `/sdlc:intent I1` opens it (writing `proposed: [I1]` on the change's intent) or it is struck".

docs/REFERENCE.md:1885: it says each proposed intent title is carried, never silently gone, "until `/sdlc:intent I1` opens it (writing `proposed: [I1]` on the change's intent) or it is struck". Opening it doesn't end that. The line stays open in the direction doc, `status --json` still lists it under `direction.intents`, and `retro-commit` still refuses a doc that drops it until it has been struck (`cmd_retro_commit()` checks only the doc's status, not any `proposed:` line). Edit the sentence to say that `/sdlc:intent I1` opens it, writing `proposed: [I1]` on the change's intent, but the line stays open until a retrospective strikes it (`Done: <change>` once follow-through scores it done, else `Dropped:` or `Revised →`). `templates/direction.md`'s `## Proposed intents` prompt has the same "until a change opens it" wording and is worth aligning in the same edit.

Evidence: docs/REFERENCE.md:1885
Class: docs review, round 1
Disposition: fixed
By: docs

## F11. [nit] [context] the `direction` key's comment says "goals and milestones", and the doc now holds proposed intents too

docs/REFERENCE.md:49: the `direction` key's comment says "goals and milestones", and the doc now holds proposed intents too

Evidence: docs/REFERENCE.md:49
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F12. [nit] [context] the `direction doc` entry, and `direction` at line 68, list goals, milestones and the next major release but not the proposed intents, which the new `proposed:` entry points at

docs/FEATURES.md:172: the `direction doc` entry, and `direction` at line 68, list goals, milestones and the next major release but not the proposed intents, which the new `proposed:` entry points at

Evidence: docs/FEATURES.md:172
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
