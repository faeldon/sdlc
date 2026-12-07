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

Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] `pipeline_counts()` sets `accepts` to every attempt in `build/land-accept.md`.

scripts/factory_records.py:1109: `pipeline_counts()` sets `accepts` to every attempt in `build/land-accept.md`. `precheck` now writes there too (PASS, FAIL and held). The retrospective's `landing.accept_stops` (`scripts/retro.py:1300`) would therefore count one "stop for the person" for nearly every factory change with checks, although nobody was stopped. That inflates the figure this change is meant to reduce, and makes `docs/REFERENCE.md:1578` ("each a stop for the person") false. Fix: have `precheck`'s attempts, run and held alike, carry a marker line in the record (for example `By: precheck`, written through `_write_accept()`), and leave those out of `accepts`. Add a test with one precheck attempt and one landing attempt that expects `accepts == 1`, and say in REFERENCE.md that a precheck attempt isn't counted.

Evidence: scripts/factory_records.py:1109
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] the five `wait_*` fields don't always add up to `ready_wait`.

scripts/metrics.py:1811: the five `wait_*` fields don't always add up to `ready_wait`. Each of the first four is rounded to minutes on its own, and `max(0, …)` hides the overflow. For example, `ready_wait` of 120s with checks, asked and train at 40s each writes `ready_wait=2 wait_checks=1 wait_asked=1 wait_train=1 wait_slot=0 wait_rest=0`, which sums to 3 (I ran `lead_trailer()` with those values). This breaks R2, R3, the intent's Outcome and the new docstring and REFERENCE.md text, and it skews the retrospective's shares on short waits. Fix: round cumulatively, so each field is `_minutes(running total through this cause) - _minutes(running total before it)` and `wait_rest` is `ready_wait` minus the rounded running total through `slot`, never negative. Add this case to `test_lead_trailer_writes_the_split_after_ready_wait`.

Evidence: scripts/metrics.py:1811
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] `train_spans()` leaves a `began` with no end open until every later close, even after a later train has begun.

scripts/factory_records.py:1272: `train_spans()` leaves a `began` with no end open until every later close, even after a later train has begun. Only one train can be under way, so a lost end row (`_log_train()` swallows `OSError`, or the state file is removed by hand) would put all later changes' waits under `train`. End an open span at the next different `began`

Evidence: scripts/factory_records.py:1272
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F4. [nit] [correctness] the new `precheck` paragraph has a line well past the wrap width of its neighbours

plugins/factory/skills/build/SKILL.md:719: the new `precheck` paragraph has a line well past the wrap width of its neighbours

Evidence: plugins/factory/skills/build/SKILL.md:719
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [important] [correctness] R7 says checks run only when every command is read-only, but every `precheck` test has a single check, so a `cmd_precheck()` that judged only the first (`checks[:1]`) would pass them all and run an off-list command unattended; add a `checks.md` with a read-only check first and `touch <marker>` second, and assert it is held, naming the second, and the marker is absent

tests/test_land.py: R7 says checks run only when every command is read-only, but every `precheck` test has a single check, so a `cmd_precheck()` that judged only the first (`checks[:1]`) would pass them all and run an off-list command unattended; add a `checks.md` with a read-only check first and `touch <marker>` second, and assert it is held, naming the second, and the marker is absent

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: fixed
By: test

## F6. [important] [correctness] R7's "or the checks can't be read, it runs nothing" has no test, and dropping `held = unread` in `cmd_precheck()` fails none; add a `checks.md` that preflight reports a problem for (a `## ` section with no command block), and assert a held attempt with that problem, exit 0, no `runs/ready-waits.jsonl` row

tests/test_land.py: R7's "or the checks can't be read, it runs nothing" has no test, and dropping `held = unread` in `cmd_precheck()` fails none; add a `checks.md` that preflight reports a problem for (a `## ` section with no command block), and assert a held attempt with that problem, exit 0, no `runs/ready-waits.jsonl` row

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: fixed
By: test

## F7. [important] [correctness] in `test_precheck_refuses_outside_stage_build`, `record.unlink()` followed by `assert not record.exists()` can't fail, so R7's "writes nothing" is unproved for `build/land-accept.md`; assert the record is absent after each of the first three refusals, and that the unvouched record's text is unchanged after the fourth, before removing it

tests/test_land.py: in `test_precheck_refuses_outside_stage_build`, `record.unlink()` followed by `assert not record.exists()` can't fail, so R7's "writes nothing" is unproved for `build/land-accept.md`; assert the record is absent after each of the first three refusals, and that the unvouched record's text is unchanged after the fourth, before removing it

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: fixed
By: test

## F8. [important] [correctness] R11's third part, that the land skill's Step 3 runs `accept` only for checks not `passed`, has no test or check, so reverting that edit in `plugins/factory/skills/land/SKILL.md` fails nothing; add an assertion on Step 3's text using `LAND_SKILL`, joining its lines and squeezing spaces and looking for the short token ``not `passed` ``

tests/test_land.py: R11's third part, that the land skill's Step 3 runs `accept` only for checks not `passed`, has no test or check, so reverting that edit in `plugins/factory/skills/land/SKILL.md` fails nothing; add an assertion on Step 3's text using `LAND_SKILL`, joining its lines and squeezing spaces and looking for the short token ``not `passed` ``

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: fixed
By: test

## F9. [nit] [correctness] `HAND_GATE` has one attempt, so R3's "sum of `Waited:` over the attempts" would pass if only the last were read; add a second attempt that splits the 240 seconds

tests/test_archive.py:2495: `HAND_GATE` has one attempt, so R3's "sum of `Waited:` over the attempts" would pass if only the last were read; add a second attempt that splits the 240 seconds

Evidence: tests/test_archive.py:2495
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F10. [nit] [correctness] the `failed` case of `test_a_failed_held_or_stale_precheck_lands_as_today` never asserts that `precheck` recorded `FAIL`, so it would still pass if `false` were held instead; assert the verdict for each case

tests/test_land.py:2065: the `failed` case of `test_a_failed_held_or_stale_precheck_lands_as_today` never asserts that `precheck` recorded `FAIL`, so it would still pass if `false` were held instead; assert the verdict for each case

Evidence: tests/test_land.py:2065
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F11. [nit] [correctness] nothing pins R9's Step 4 wording (checks passed, failed or held and why) in the build skill

tests/test_skills.py:2370: nothing pins R9's Step 4 wording (checks passed, failed or held and why) in the build skill

Evidence: tests/test_skills.py:2370
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F12. [important] [correctness] the retrospective's `accept_stops` counts every attempt in `build/land-accept.md`, so it now counts `precheck`'s attempts too, including a held one that ran nothing.

scripts/factory_records.py:1109: the retrospective's `accept_stops` counts every attempt in `build/land-accept.md`, so it now counts `precheck`'s attempts too, including a held one that ran nothing. `docs/REFERENCE.md:1578` says each of those attempts is "a stop for the person", and the report prints them as "Accept stops". In a scratch repo, a held `precheck` and a passed one each left 1 counted attempt, with no landing step and no prompt. Count only the landing's attempts (leave out held ones and `precheck`'s runs), with a test, and keep REFERENCE's sentence true.

Evidence: scripts/factory_records.py:1109
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F13. [important] [context] it says "After your yes the skill runs each change's acceptance checks and cases behind their own prompts".

plugins/factory/README.md:142: it says "After your yes the skill runs each change's acceptance checks and cases behind their own prompts". The land skill's Step 3 now runs `accept` only for a change whose checks aren't `passed`. Edit to "runs the acceptance checks not already passed on the build as it stands (the build's `precheck`), and any cases still unnoted, behind their own prompts".

Evidence: plugins/factory/README.md:142
Class: docs review, round 1
Disposition: fixed
By: docs

## F14. [important] [context] it says each acceptance check shown in the question is "run then through `factory.py accept` behind the harness's own prompt".

plugins/factory/README.md:172: it says each acceptance check shown in the question is "run then through `factory.py accept` behind the harness's own prompt". A check the question shows as passed isn't run after the yes, only again as stacked by the train. Edit to "each one not already passed (shown as passed otherwise) run then through `factory.py accept` …".

Evidence: plugins/factory/README.md:172
Class: docs review, round 1
Disposition: fixed
By: docs

## F15. [important] [context] it says a board card shows how the acceptance checks' last run went "once a factory landing has run them".

docs/REFERENCE.md:783: it says a board card shows how the acceptance checks' last run went "once a factory landing has run them". `precheck` now writes `build/land-accept.md` during the build, and the card reads its last verdict (`accept_verdict()`, `board.html`), so `passed` or `failed` shows before any landing. Edit to "once the factory has run them (its build's `precheck` or its landing)". A held attempt has no verdict, so the card shows the count alone.

Evidence: docs/REFERENCE.md:783
Class: docs review, round 1
Disposition: fixed
By: docs

## F16. [important] [context] it says `accept_stops` is "the attempts in `build/land-accept.md`, each a stop for the person".

docs/REFERENCE.md:1578: it says `accept_stops` is "the attempts in `build/land-accept.md`, each a stop for the person". `precheck` now adds passed, failed and held attempts to that file during the build, with no prompt, and `retro` counts every `## Attempt` section. So a change nobody was asked about now counts as a stop. Either leave `precheck`'s attempts out of the count so the sentence holds, or say here that the count includes them and that they stop nobody.

Evidence: docs/REFERENCE.md:1578
Class: docs review, round 1
Disposition: fixed
By: docs

## F17. [nit] [context] "so a person sees them and answers the prompt" is about ship.

docs/REFERENCE.md:934: "so a person sees them and answers the prompt" is about ship. A pointer saying a factory build's `precheck` runs read-only-listed checks under the build's yes would stop a host reading it as covering every path.

Evidence: docs/REFERENCE.md:934
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F18. [nit] [context] `acceptance checks` is still "run by `sdlc.py accept` at ship and at a landing".

docs/FEATURES.md:54: `acceptance checks` is still "run by `sdlc.py accept` at ship and at a landing". The factory build's `precheck` now runs them too, as the entry below it says.

Evidence: docs/FEATURES.md:54
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F19. [nit] [context] the "What it leaves in the change's folder" tree doesn't list `runs/ready-waits.jsonl`.

plugins/factory/README.md:577: the "What it leaves in the change's folder" tree doesn't list `runs/ready-waits.jsonl`. REFERENCE.md *Metrics* does name it.

Evidence: plugins/factory/README.md:577
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F20. [nit] [context] "`gate` and `accept` refuse to add to it" now applies to `precheck` too.

plugins/factory/README.md:242: "`gate` and `accept` refuse to add to it" now applies to `precheck` too.

Evidence: plugins/factory/README.md:242
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F21. [pre-existing] [context] it calls every counted attempt in `build/land-accept.md` "a stop for the person".

docs/REFERENCE.md:1581: it calls every counted attempt in `build/land-accept.md` "a stop for the person". The train loop also records an attempt there when it runs `accept` itself on a stacked change (`RUN_STEPS` in `landing.py`), and that stops nobody. This change only leaves `precheck`'s attempts out of the count.

Evidence: docs/REFERENCE.md:1581
Class: docs review, round 2
Disposition: recorded
By: docs

## F22. [important] [correctness] D3 breaks the rerun of an `auto` landing whose commit failed.

plugins/factory/scripts/landing.py:849: D3 breaks the rerun of an `auto` landing whose commit failed. After `sdlc.py ship` has stamped `stage: shipped`, `accept_build()` returns `HEAD`, so the `PASS` recorded on the uncommitted build no longer matches. `land_parts()` then marks the checks unpassed, and `_land_readiness(…, "auto")` refuses with "the gate is the person's: acceptance checks to run: n". The train's reading ejects the change on that refusal, and a direct `land --by auto` rerun refuses too, even when the cause was only git's index lock. Before D3 a change with checks could never land as `auto`, so this path is new. Fix: for a change shipped but not committed (`_commit_failed()`), don't raise the `checks` signal, or have `_accept_state()` compare against the uncommitted build's digest, since the checks were already required before ship stamped it. Add a test: passed checks, `cmd_land(…, "auto")` with a failing commit hook, then a rerun that commits with `Sdlc-Landed: by=auto`.

Evidence: plugins/factory/scripts/landing.py:849
Class: code review, round 3
Disposition: fixed
By: code

## F23. [nit] [contract] `passed` comes from `_accept_state()`, which doesn't check `vouched()`.

plugins/factory/scripts/landing.py:553: `passed` comes from `_accept_state()`, which doesn't check `vouched()`. With D3, a hand-written `build/land-accept.md` now makes `land-check` report `clear` and "passed on the build as it stands". `land` still refuses it through `forged_records()`, so nothing lands. Mark `passed` only for a vouched record

Evidence: plugins/factory/scripts/landing.py:553
Class: code review, round 3
Disposition: minor
Reason: raised again, reworded, by round 4 of its review, which it is filed from
By: code

## F24. [nit] [contract] `passed` is one flag for the whole change, copied onto every check.

plugins/factory/scripts/landing.py:553: `passed` is one flag for the whole change, copied onto every check. It is correct today, since the record has one verdict, but a later per-check reader would take it for a per-check result. A comment saying so would help

Evidence: plugins/factory/scripts/landing.py:553
Class: security review, round 3
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F25. [important] [context] the list of risk signals that keep a batch from approving itself still names "acceptance checks" with no qualifier.

plugins/factory/README.md:177: the list of risk signals that keep a batch from approving itself still names "acceptance checks" with no qualifier. Since D3, `land_signals()` counts only checks not `passed` on the build as it stands, so a batch whose checks all passed can approve itself. Edit "acceptance checks" to "acceptance checks not already passed on the build as it stands". The land skill's signal list already says this.

Evidence: plugins/factory/README.md:177
Class: docs review, round 3
Disposition: fixed
By: docs

## F26. [nit] [correctness] for a change shipped but not committed, `passed` ignores the record's verdict, so a vouched `FAIL` or held attempt also shows as "passed on the build as it stands".

plugins/factory/scripts/landing.py:558: for a change shipped but not committed, `passed` ignores the record's verdict, so a vouched `FAIL` or held attempt also shows as "passed on the build as it stands". `cmd_land()` never ships such a change, so only an uncommitted ship by hand reaches this. Requiring `_accept_state(where, folder, settled=True) == "PASS"` in that branch would close it

Evidence: plugins/factory/scripts/landing.py:558
Class: code review, round 4
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F27. [important] [correctness] a change that is shipped but not committed shows its checks as `passed` even when the latest vouched accept attempt is `FAIL`.

plugins/factory/scripts/landing.py:558: a change that is shipped but not committed shows its checks as `passed` even when the latest vouched accept attempt is `FAIL`. After a passed `precheck` and a refused commit, I edited `checks.md` to a failing command and ran `factory.py accept 001`, which recorded `FAIL`. `land-check` still showed `passed: true`, no signals and `clear: true`, and `land 001 --by auto` committed with `Sdlc-Landed: by=auto`. R12 says a `FAIL` record shows unpassed. Fix: have the `_shipped_uncommitted()` branch also require the latest attempt to be `PASS` (`_accept_state(where, folder, settled=True) == "PASS"`), and add a test where a failed `accept` after the refused commit leaves the checks unpassed and `auto` refused.

Evidence: plugins/factory/scripts/landing.py:558
Class: behaviour review, round 4
Disposition: fixed
By: behaviour

## F28. [important] [correctness] a change that is shipped but not committed still shows its checks as `passed` after `checks.md` is edited and not run.

plugins/factory/scripts/landing.py:558: a change that is shipped but not committed still shows its checks as `passed` after `checks.md` is edited and not run. After a passed `precheck` and a refused commit, I changed the check to `false`. `land-check` showed `passed: true`, no signals and `clear: true`. `land 001 --by auto` then committed with `Sdlc-Landed: by=auto`, and the train's next step was `close`, so the new command never ran. R12 says a record is stale when `checks.md` changed since it, and its checks then show unpassed. Fix: while the commit has failed, still require `checks.md` and the build to match what the `PASS` ran on (for example, `accept_build()` keeps giving the uncommitted digest while `_commit_failed()`; I haven't tried this). Add a test that edits `checks.md` after the refused commit, runs no `accept`, and expects the checks unpassed and `auto` refused.

Evidence: plugins/factory/scripts/landing.py:558
Class: behaviour review, round 5
Disposition: fixed
By: behaviour

## F29. [pre-existing] [correctness] `_land_readiness()` asks for `accept` only at `stage: test`.

plugins/factory/scripts/landing.py:1630: `_land_readiness()` asks for `accept` only at `stage: test`. So `land --by person` on a change shipped with its commit refused would commit even with its checks unpassed. This change leaves that condition as it was, and `auto` is refused by the signal. I found this by reading the code and did not run the `--by person` case.

Evidence: plugins/factory/scripts/landing.py:1630
Class: behaviour review, round 6
Disposition: recorded
By: behaviour

## F30. [nit] [correctness] `verdicts --record` now writes `STEP: precheck` to `runs/step.md`, but `precheck` is neither in `AT` nor treated like `handback`, so the factory card loses its step track while this step is current.

scripts/board.py:85: `verdicts --record` now writes `STEP: precheck` to `runs/step.md`, but `precheck` is neither in `AT` nor treated like `handback`, so the factory card loses its step track while this step is current. Handle `precheck` with `handback` and `done` (the decision is in), and add a case beside `test_a_handback_step_fills_the_track`. I found this by reading the code and did not run it.

Evidence: scripts/board.py:85
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F31. [nit] [context] `acceptance checks` is still "run by `sdlc.py accept` at ship and at a landing", but the factory build's `precheck` now runs them too, as the entry below it says.

docs/FEATURES.md:54: `acceptance checks` is still "run by `sdlc.py accept` at ship and at a landing", but the factory build's `precheck` now runs them too, as the entry below it says.

Evidence: docs/FEATURES.md:54
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F32. [nit] [context] "`gate` and `accept` refuse to add to it" now applies to `precheck` too.

plugins/factory/README.md:270: "`gate` and `accept` refuse to add to it" now applies to `precheck` too.

Evidence: plugins/factory/README.md:270
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F33. [nit] [context] the factory build's `calls:` list doesn't include `precheck`.

docs/PROCESS.md:36: the factory build's `calls:` list doesn't include `precheck`. The list already left out several of the skill's commands before this change, such as `park` and `restart`.

Evidence: docs/PROCESS.md:36
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
