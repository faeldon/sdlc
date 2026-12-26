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

## F1. [nit] [correctness] `cmd_upgrade` loops over `(*UPGRADE_SCAFFOLDS, "plan.md")` and then skips `plan.md` with a second `continue`.

scripts/sdlc.py:3851: `cmd_upgrade` loops over `(*UPGRADE_SCAFFOLDS, "plan.md")` and then skips `plan.md` with a second `continue`. Reporting `kept` for an existing plan is correct. A plain `if (folder / "plan.md").exists(): report["kept"].append("plan.md")` after the scaffold loop would say it more directly.

Evidence: scripts/sdlc.py:3851
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the comment above `STEP` was cut down.

scripts/run_records.py:200: the comment above `STEP` was cut down. Check `STEP_RE`, `STEP` and `AGENT_TIMEOUT` for uses left over now that `first_build()` is gone. This is a check I didn't make; ruff and the gate would catch an unused import, not an unused constant.

Evidence: scripts/run_records.py:200
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] tests/test_land.py:~560: the `assert not (folder / "plan.md").exists() or plan` line tests the fixture and does nothing for the change

tests/test_land.py:~560: the `assert not (folder / "plan.md").exists() or plan` line tests the fixture and does nothing for the change

Evidence: reviews/round-1/test.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the `Sdlc-Spec:` format line is now one very long line, past the wrap the surrounding prose keeps.

docs/REFERENCE.md:3566: the `Sdlc-Spec:` format line is now one very long line, past the wrap the surrounding prose keeps. Re-wrap it.

Evidence: docs/REFERENCE.md:3566
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the stage diagram still says "plan mode writes plan.md, then the code".

docs/PROCESS.md:37: the stage diagram still says "plan mode writes plan.md, then the code". It is true for a build by hand and is a diagram, so I left it. A "(by hand)" would match the other updated maps.

Evidence: docs/PROCESS.md:37
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
