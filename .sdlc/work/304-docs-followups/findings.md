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
> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.

## F1. [important] [correctness] "since the landing reviews the diff again either way" is false.

plugins/factory/agents/arbiter.md:53: "since the landing reviews the diff again either way" is false. `skills/land/SKILL.md` says "The factory's review rounds stand in for ship's review", and the landing starts reviewers only for cases such as a resolved conflict or a landing fix. The arbiter uses this sentence to decide how to lean when in doubt, so it must not promise a second review. Drop the `since …` clause, or say that only a change shipped by hand (`/sdlc:ship`) gets its diff reviewed again.

Evidence: plugins/factory/agents/arbiter.md:53
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] "the landing shows it with its own review before a person approves the commit" is false for the landing.

plugins/factory/agents/approver.md:13: "the landing shows it with its own review before a person approves the commit" is false for the landing. It has no review of its own, and a clear batch approves itself (`by=auto`). Reword to something like: "and the landing shows it at its question (`/sdlc:ship`, for a change shipped by hand, shows it with its own review)", without saying that a person always approves the commit.

Evidence: plugins/factory/agents/approver.md:13
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] the reworded `description` still reads "in the change's worktree,.

plugins/factory/agents/approver.md:3: the reworded `description` still reads "in the change's worktree,. It recommends only", with a stray `,` before the full stop

Evidence: plugins/factory/agents/approver.md:3
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [correctness] "after a person has seen each one" does not always hold for the landing now named here.

plugins/factory/agents/reviewer-behaviour.md:55: "after a person has seen each one" does not always hold for the landing now named here. A check changed since the yes can run unattended once the approver and the read-only list clear it, and `reviewer-test.md:52` says the same thing

Evidence: plugins/factory/agents/reviewer-behaviour.md:55
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [important] [correctness] the reworded line says "the landing reviews the diff again either way", but a factory landing runs no second review.

plugins/factory/agents/arbiter.md:53: the reworded line says "the landing reviews the diff again either way", but a factory landing runs no second review. `plugins/factory/skills/land/SKILL.md:21` says "The factory's review rounds stand in for ship's review". Only a hand ship reviews again. Say so without the phrase "`/sdlc:ship` reviews the diff", which the change's second check rejects.

Evidence: plugins/factory/agents/arbiter.md:53
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F6. [important] [correctness] the reworded line says "the landing shows it with its own review before a person approves the commit", but `/sdlc-factory:land` has no review of its own (same line of the land skill).

plugins/factory/agents/approver.md:13: the reworded line says "the landing shows it with its own review before a person approves the commit", but `/sdlc-factory:land` has no review of its own (same line of the land skill). Its question can also pass itself (`Sdlc-Landed: by=auto`). Keep "its own review" for the hand ship only, and don't promise that a person approves every factory landing.

Evidence: plugins/factory/agents/approver.md:13
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F7. [important] [context] it now says "the landing shows it with its own review before a person approves the commit.

plugins/factory/agents/approver.md:13: it now says "the landing shows it with its own review before a person approves the commit. Nothing reaches `main` on your word". `/sdlc-factory:land` runs no review of its own, because the factory's rounds stand in for ship's (`plugins/factory/skills/land/SKILL.md:21`, `plugins/factory/README.md:73-75`). A clear batch also approves itself with no person asked. Both sentences held for `/sdlc:ship`, and "the landing" made them wrong. Edit lines 12-14 to something like: "`factory.py` writes it to `.sdlc/work/NNN-slug/decision.md`, and the landing reads it: `/sdlc-factory:land` asks a person when the batch carries a risk signal (an ESCALATE is one) and otherwise lands on its own; `/sdlc:ship` shows it with its own review before a person approves the commit." Drop or qualify "Nothing reaches `main` on your word" to match, and keep "you never commit, push, merge or change a file".

Evidence: plugins/factory/agents/approver.md:13
Class: docs review, round 1
Disposition: fixed
By: docs

## F8. [important] [context] it now says "since the landing reviews the diff again either way".

plugins/factory/agents/arbiter.md:53: it now says "since the landing reviews the diff again either way". `/sdlc-factory:land` does not review the diff again: reviewers run there only for a conflict resolved or a fix made while landing. Only `/sdlc:ship`, by hand, reviews it again. This matters because the arbiter uses the sentence to weigh what it drops. Edit it to say that a dropped change gets no second review at `/sdlc-factory:land`, only at `/sdlc:ship` for a change shipped by hand, so "When in doubt, read more before you decide; a dropped change that was real is worse than a kept one that wasn't."

Evidence: plugins/factory/agents/arbiter.md:53
Class: docs review, round 1
Disposition: fixed
By: docs

## F9. [nit] [context] "a person reads what you dropped at … `/sdlc-factory:land`'s question" overstates it, and the same phrase is in the reviewers' prompts.

plugins/factory/agents/arbiter.md:13: "a person reads what you dropped at … `/sdlc-factory:land`'s question" overstates it, and the same phrase is in the reviewers' prompts. The question's `shown` text lists checks, steps, cases, undone notes, decisions, recovery lines and nits, not reviews or dropped findings. The intent asked for this wording, so "can read it in the change's folder at the landing" would be closer.

Evidence: plugins/factory/agents/arbiter.md:13
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F10. [nit] [context] "after a person has seen each one" does not hold under autopilot, which runs checks that pass the read-only list with no person reading them.

plugins/factory/agents/reviewer-behaviour.md:55: "after a person has seen each one" does not hold under autopilot, which runs checks that pass the read-only list with no person reading them. `reviewer-test.md:52` says the same.

Evidence: plugins/factory/agents/reviewer-behaviour.md:55
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F11. [nit] [context] the description has a stray comma and period, "in the change's worktree,.".

plugins/factory/agents/approver.md:3: the description has a stray comma and period, "in the change's worktree,.". It was there before this change, on a line this change rewrote.

Evidence: plugins/factory/agents/approver.md:3
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
