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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-18-1
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] scripts/metrics.py:~322: `BY_HAND_OPENERS["close"]` includes `sdlc:drop`, which R13's list leaves out.

scripts/metrics.py:~322: `BY_HAND_OPENERS["close"]` includes `sdlc:drop`, which R13's list leaves out. It is sensible, because drop runs `close`. Say so in the spec or the docs.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] in `cmd_uninstall`, `data["permissions"]["ask"]` raises a `KeyError` if the settings changed between the plan and the edit.

scripts/sdlc.py:12417: in `cmd_uninstall`, `data["permissions"]["ask"]` raises a `KeyError` if the settings changed between the plan and the edit. Use `.get("ask", [])`.

Evidence: scripts/sdlc.py:12417
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] the `measure_change` docstring was rewrapped in an unrelated hunk.

scripts/closing.py:626: the `measure_change` docstring was rewrapped in an unrelated hunk. It adds diff noise and nothing else.

Evidence: scripts/closing.py:626
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [contract] `_gap_line()` prints a template line as it is; `repr`-escaping it, as the `origin:` detail does, would keep terminal control characters out of the refusal

scripts/sdlc.py:1371: `_gap_line()` prints a template line as it is; `repr`-escaping it, as the `origin:` detail does, would keep terminal control characters out of the refusal

Evidence: scripts/sdlc.py:1371
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F5. [nit] [correctness] the R12 and R13 tests live in `tests/test_metrics.py`, while the plan names a different file for some of them.

tests/test_output_checks.py: the R12 and R13 tests live in `tests/test_metrics.py`, while the plan names a different file for some of them. Update `plan.md`'s Tests section to match.

Evidence: tests/test_output_checks.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [pre-existing] [context] docs/REFERENCE.md:~550: the added sentence "No hook runs before a shell call; *Output checks*, below, say why" is loose.

docs/REFERENCE.md:~550: the added sentence "No hook runs before a shell call; *Output checks*, below, say why" is loose. The section below explains why checks replace a hook only by implication. This is wording from this change, not a false statement, so I raised no CHANGE.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: recorded
By: docs

## F7. [nit] [context] docs/REFERENCE.md:~535: "*Output checks*, below, say why" promises a reason that section doesn't give outright.

docs/REFERENCE.md:~535: "*Output checks*, below, say why" promises a reason that section doesn't give outright. Say "see *Output checks*, below".

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [nit] [context] docs/REFERENCE.md:~240-250: *Attribution* notes that uninstall removes the attribution object only when it still matches exactly.

docs/REFERENCE.md:~240-250: *Attribution* notes that uninstall removes the attribution object only when it still matches exactly. The new `ask` rule gets no matching sentence on its uninstall path, though the uninstall description does name it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
