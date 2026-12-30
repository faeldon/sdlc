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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-30-3
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] skills/release/SKILL.md (Step 1 `pull` line): it says "the release found of `pull.remote`'s `main`", but the base is `git.base`.

skills/release/SKILL.md (Step 1 `pull` line): it says "the release found of `pull.remote`'s `main`", but the base is `git.base`. Close's skill uses `<git.base>`, and a host on `master` would misread this.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [correctness] scripts/closing.py (`_landing_refusals()`, diverged branch): the hand fix is `git branch <name> <trunk>` then `git reset --keep <tip>`.

scripts/closing.py (`_landing_refusals()`, diverged branch): the hand fix is `git branch <name> <trunk>` then `git reset --keep <tip>`. The refusal doesn't say the main checkout must be on `<trunk>` for the `reset`, though close already requires that. A short clause would make the recipe self-contained.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [pre-existing] [contract] `_remote_tip()` takes the first line of a tail-matched `ls-remote` rather than the line whose refname is exactly `refs/heads/<branch>`

scripts/closing.py:2421: `_remote_tip()` takes the first line of a tail-matched `ls-remote` rather than the line whose refname is exactly `refs/heads/<branch>`

Evidence: scripts/closing.py:2421
Class: security review, round 1
Disposition: recorded
By: security

## F4. [nit] [contract] take the line whose second column is exactly `refs/heads/{trunk}` rather than the first line of `ls-remote`'s output

scripts/closing.py:2594: take the line whose second column is exactly `refs/heads/{trunk}` rather than the first line of `ls-remote`'s output

Evidence: scripts/closing.py:2594
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F5. [nit] [correctness] no test runs the release `--check` behind case through to a run with `left` (a file in the way).

`tests/test_base_pull.py`: no test runs the release `--check` behind case through to a run with `left` (a file in the way). R12 doesn't require it, since only close's `left` is specified.

Evidence: tests/test_base_pull.py
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F6. [important] [context] docs/REFERENCE.md:~357: The new paragraph lists `pull`'s `state` values as `current`, `ahead`, `pulled`, `diverged`, `left`, `unreadable` or `absent`.

docs/REFERENCE.md:~357: The new paragraph lists `pull`'s `state` values as `current`, `ahead`, `pulled`, `diverged`, `left`, `unreadable` or `absent`. It then says "`behind` there is what the run would pull". `skills/close/SKILL.md` and `skills/release/SKILL.md` both branch on `pull.state` being `behind`, and `closing.py` (~1626) handles that state. `behind` is a value the reader needs, so add `behind` (only under `--check`) to the list.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
By: docs

## F7. [nit] [context] skills/close/SKILL.md:~114: the new `pull` paragraph is added mid-line, right before "**If there are refusals, stop here**".

skills/close/SKILL.md:~114: the new `pull` paragraph is added mid-line, right before "**If there are refusals, stop here**". It sits on the same line as the preceding text, so it reads as run-on.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [nit] [context] skills/release/SKILL.md:~97: the new `pull` sentence hard-codes `main` where the surrounding text also says `main`, but the Step 2 text uses `<git.base>`.

skills/release/SKILL.md:~97: the new `pull` sentence hard-codes `main` where the surrounding text also says `main`, but the Step 2 text uses `<git.base>`.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F9. [nit] [correctness] it says "the release found of `pull.remote`'s `main`", but the base is `git.base`.

skills/release/SKILL.md:98: it says "the release found of `pull.remote`'s `main`", but the base is `git.base`. Close's skill uses `<git.base>`, and a host on `master` would misread this.

Evidence: skills/release/SKILL.md:98
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F10. [nit] [correctness] the hand fix is `git branch <name> <trunk>` then `git reset --keep <tip>`.

scripts/closing.py:1615: the hand fix is `git branch <name> <trunk>` then `git reset --keep <tip>`. The refusal doesn't say the main checkout must be on `<trunk>` for the `reset`, though close already requires that. A short clause would make the recipe self-contained.

Evidence: scripts/closing.py:1615
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F11. [nit] [correctness] no test runs the release `--check` behind case through to a run with `left` (a file in the way).

tests/test_base_pull.py: no test runs the release `--check` behind case through to a run with `left` (a file in the way). R12 doesn't require it, since only close's `left` is specified.

Evidence: tests/test_base_pull.py
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F12. [nit] [correctness] the diverged refusal's advice text includes `git reset --keep`.

scripts/closing.py:1633: the diverged refusal's advice text includes `git reset --keep`. It is only text for the person, and R14's walk covers `landing_pull`, not `_pull_refusals`, so the pin doesn't trip. A later reader might still stumble over it

Evidence: scripts/closing.py:1633
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F13. [nit] [context] says `pull.remote`'s `main` where the same change's close and release text elsewhere write `<git.base>`; a host on `master` would read it wrong {docs S low}.

skills/release/SKILL.md:97: says `pull.remote`'s `main` where the same change's close and release text elsewhere write `<git.base>`; a host on `master` would read it wrong {docs S low}.

Evidence: skills/release/SKILL.md:97
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
