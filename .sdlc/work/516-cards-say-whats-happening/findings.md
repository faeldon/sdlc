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

Skill evals: ran, 0 of 1; environment: close; run: .sdlc/reports/cases-2026-12-22-1
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] `_run_deploy`'s docstring wraps mid-sentence with a short line ("`waiting`).

scripts/closing.py:1092: `_run_deploy`'s docstring wraps mid-sentence with a short line ("`waiting`). Past `DEPLOY_TIMEOUT` its whole"); reflow it

Evidence: scripts/closing.py:1092
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `patch_ask_builds` repeats `factory.read_patch_ask`'s parsing as a pinned copy.

scripts/run_records.py:1346: `patch_ask_builds` repeats `factory.read_patch_ask`'s parsing as a pinned copy. R12 asked only for the regexes to move, and tests pin the match. This is acceptable, but a later change could have one reader produce both shapes

Evidence: scripts/run_records.py:1346
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] `_person_command()` should refuse a `command` that holds control characters (`\n`, `\r`, ESC), as it refuses an empty one, so the one-line `deploy_line()` and the board's copy button never carry a second line or a terminal escape

scripts/closing.py:324: `_person_command()` should refuse a `command` that holds control characters (`\n`, `\r`, ESC), as it refuses an empty one, so the one-line `deploy_line()` and the board's copy button never carry a second line or a terminal escape

Evidence: scripts/closing.py:324
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [correctness] the timeout case in `test_a_handover_exit_is_waiting` runs a real `sleep 5` with a 1s timeout, which costs about a second per run

tests/test_deploy.py: the timeout case in `test_a_handover_exit_is_waiting` runs a real `sleep 5` with a 1s timeout, which costs about a second per run

Evidence: tests/test_deploy.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [correctness] R17's check spot-checks a few phrases per doc and not every location the spec lists, such as the board's words in the other docs

.sdlc/work/516-cards-say-whats-happening/checks.md: R17's check spot-checks a few phrases per doc and not every location the spec lists, such as the board's words in the other docs

Evidence: .sdlc/work/516-cards-say-whats-happening/checks.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [context] `plugins/factory/skills/land/resume.md:15` and `plugins/factory/skills/autopilot/SKILL.md:124`: both still say only "a deploy that stopped".

`plugins/factory/skills/land/resume.md:15` and `plugins/factory/skills/autopilot/SKILL.md:124`: both still say only "a deploy that stopped". The train and autopilot now also stop on a `waiting` deploy. The README covers the waiting case, so this is a small gap.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [context] `docs/REFERENCE.md`, in the *Configuration* paragraph on `land_deploy`: the key's example comment says "recorded waiting" but doesn't name `person_command`.

`docs/REFERENCE.md`, in the *Configuration* paragraph on `land_deploy`: the key's example comment says "recorded waiting" but doesn't name `person_command`. The prose below the example does, so this is cosmetic.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [nit] [correctness] R15 names long words for both D6 and R1, but the fixture's ledger gives words to D6 only, so nothing shows a direction's words stay off the card

tests/test_board.py:300: R15 names long words for both D6 and R1, but the fixture's ledger gives words to D6 only, so nothing shows a direction's words stay off the card

Evidence: tests/test_board.py:300
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F9. [important] [correctness] during a patch round on a change whose landing stopped or was put back, the card's red row still says "Landing stopped at <step> · fix it, then land again" above `→ now: patching · <step>`, so the person is told to fix and land while the factory is patching.

scripts/board.py:759: during a patch round on a change whose landing stopped or was put back, the card's red row still says "Landing stopped at <step> · fix it, then land again" above `→ now: patching · <step>`, so the person is told to fix and land while the factory is patching. While `entry["patching"]` is set, make the row and its hover say the patch round is running and to wait for it (e.g. "Landing stopped at <step> · patch round <k> is fixing it, wait"), leave `column()` and `needs_of()` alone, and pin it with a test that has both a land stop and a running round

Evidence: scripts/board.py:759
Class: ux review, landing round 1
Disposition: fixed
By: ux

## F10. [nit] [context] the collapsed card's pill is described as "its live step, else its first badge"; a running patch round's `patching · <step>` now takes that place first, which "live step" covers only loosely

docs/REFERENCE.md:1143: the collapsed card's pill is described as "its live step, else its first badge"; a running patch round's `patching · <step>` now takes that place first, which "live step" covers only loosely

Evidence: docs/REFERENCE.md:1143
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F11. [nit] [context] "its drawer adds a table of the rounds" now follows the `P<k>` row text, but the drawer's table still lists only `B` and `L` rounds; naming them would avoid expecting `P` rows there

docs/REFERENCE.md:1204: "its drawer adds a table of the rounds" now follows the `P<k>` row text, but the drawer's table still lists only `B` and `L` rounds; naming them would avoid expecting `P` rows there

Evidence: docs/REFERENCE.md:1204
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
