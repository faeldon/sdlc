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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-26-5
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] `.sdlc/work/589-register-moves-to-issues/decisions.md`:3: D1 and D2 are the same builder finding worded twice; fold them into one line before the landing question shows both.

`.sdlc/work/589-register-moves-to-issues/decisions.md`:3: D1 and D2 are the same builder finding worded twice; fold them into one line before the landing question shows both.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `scripts/sdlc.py` (`cmd_register_move`): the local-mode and pr-mode branches each build the config diff and the `report.update` block.

`scripts/sdlc.py` (`cmd_register_move`): the local-mode and pr-mode branches each build the config diff and the `report.update` block. Moving that into one helper next to `_move_plan` would cut the repeat.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] tests/test_register_move.py:~100: the R3 refusal for "main checkout has uncommitted changes" is exercised through `.gitignore` only, and a staged-only or untracked-file variant isn't covered

tests/test_register_move.py:~100: the R3 refusal for "main checkout has uncommitted changes" is exercised through `.gitignore` only, and a staged-only or untracked-file variant isn't covered

Evidence: reviews/round-1/test.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the new sentence joins an already wrapped paragraph and runs well past the wrap width.

docs/REFERENCE.md:509: the new sentence joins an already wrapped paragraph and runs well past the wrap width. Rewrap it.

Evidence: docs/REFERENCE.md:509
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] docs/REFERENCE.md:509 and :1335: the branch is written `sdlc-register-<hex>` in one place and `sdlc-register-<hex7>` in the other.

docs/REFERENCE.md:509 and :1335: the branch is written `sdlc-register-<hex>` in one place and `sdlc-register-<hex7>` in the other. Pick one form.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [context] the `/sdlc:setup` row lists `tune` but not `register`.

README.md:12: the `/sdlc:setup` row lists `tune` but not `register`. REFERENCE.md covers `register` and the skill's `argument-hint` names it, so this is optional.

Evidence: README.md:12
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
