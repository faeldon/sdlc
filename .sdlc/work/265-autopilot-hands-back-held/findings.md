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

## F1. [nit] [correctness] `finish()` discards the result of the hold's `stage test` move.

plugins/factory/scripts/autopilot.py:821: `finish()` discards the result of the hold's `stage test` move. `hand_back()` retries only a refused move, and only when `reading.next == done`. If the retry also fails, the run notes it, but the held reason doesn't say the change is still at `stage: build`. A cause such as "not handed back" in `why` would show this in the summary's Held section.

Evidence: plugins/factory/scripts/autopilot.py:821
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [important] [contract] Moving a held change to `stage: test` lets it land without anyone being asked.

plugins/factory/scripts/autopilot.py:819: Moving a held change to `stage: test` lets it land without anyone being asked. Autopilot can hold a change for reasons that `land-check` doesn't treat as signals: a host's own `[autopilot] guards` path (like `src/**`), the plugin's own code (`own_paths()`; in this repo `factory.py`, `autopilot.py` and `sdlc.py` aren't in `[review] sensitive`), or a `- CONTRACT:`/`- RELAX:` line in a reply. Before this change such a change stayed at `stage: build`, so `land-check` never listed it. Now it does. `land_signals()` (`landing.py:665`) has no signal for any of those causes, and `land.auto` defaults to true (`factory.py:221`), which this repo doesn't override. So a held READY change with nothing else flagged reads `clear`, and the next `/sdlc-factory:land` approves its own WAIT and commits it as `Sdlc-Landed: by=auto`. That would be code autopilot opened, specced and built unseen, held because a person must see it, landed without one ever being asked. The control the intent says stays ("a held change is still never landed by autopilot") is kept in name but bypassed in effect. Fix: make `land_signals()` raise a signal (e.g. kind `held`, "autopilot held it: <why>") for a change autopilot held, so `clear` is false and the WAIT asks. Read it from a marker the hold writes into the change folder, such as its `held:` line in `runs/autopilot.md` or a dedicated file, and copy it into `factory_records.py` if core needs it. Add a test that the handed-back change in `test_a_held_ready_change_is_handed_back_at_stage_test` comes out of `land_check` with that signal and `clear` false. Doing only the hand-back, as now, turns every hold the landing can't see into a landing nobody approves.

Evidence: plugins/factory/scripts/autopilot.py:819
Class: security review, round 1
Disposition: fixed
By: security

## F3. [important] [correctness] the builder's D1 sends a held ESCALATE to `stage: test` too, and `finish()`'s docstring says "whatever its decision".

tests/test_autopilot.py: the builder's D1 sends a held ESCALATE to `stage: test` too, and `finish()`'s docstring says "whatever its decision". No test covers that. Add one that holds a change whose `decision.md` reads ESCALATE and asserts `_stage_of(folder) == "test"`. As written, narrowing the move to READY alone would still pass every test.

Evidence: tests/test_autopilot.py
Class: test review, round 1
Disposition: fixed
By: test

## F4. [nit] [correctness] `_held_change` returns `(root, steps, out)` but its docstring says "after the whole loop" and the unused `code` variable is assigned.

tests/test_autopilot.py:1370: `_held_change` returns `(root, steps, out)` but its docstring says "after the whole loop" and the unused `code` variable is assigned. Minor tidy.

Evidence: tests/test_autopilot.py:1370
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F5. [nit] [context] "READY or ESCALATE" is stated for the hold, but the end-of-run retry in `hand_back()` only moves a change whose `verdicts` read `done`.

plugins/factory/README.md:716: "READY or ESCALATE" is stated for the hold, but the end-of-run retry in `hand_back()` only moves a change whose `verdicts` read `done`. A reader could take the retry to cover an ESCALATE the hold failed to move. The sentence could say the retry covers the `done` ones.

Evidence: plugins/factory/README.md:716
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F6. [nit] [correctness] `_held_change`'s docstring ends "after the whole loop" with no verb, and its `code` variable is assigned but unused; drop `code` and finish the sentence

tests/test_autopilot.py:1370: `_held_change`'s docstring ends "after the whole loop" with no verb, and its `code` variable is assigned but unused; drop `code` and finish the sentence

Evidence: tests/test_autopilot.py:1370
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [nit] [context] "READY or ESCALATE" is stated for the hold, but the end-of-run retry in `hand_back()` only moves a change whose `verdicts` read `done`.

plugins/factory/README.md:717: "READY or ESCALATE" is stated for the hold, but the end-of-run retry in `hand_back()` only moves a change whose `verdicts` read `done`. A reader could take the retry to cover an ESCALATE the hold failed to move. The sentence could say the retry covers the `done` ones.

Evidence: plugins/factory/README.md:717
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [nit] [context] the sentence says a held change "READY or ESCALATE" is handed back, and that "a move the hold couldn't make is retried as the run ends".

plugins/factory/README.md:807: the sentence says a held change "READY or ESCALATE" is handed back, and that "a move the hold couldn't make is retried as the run ends". Round 2 found that the end-of-run retry only covers a run whose `verdicts` read `done`, so a reader could think it also covers an ESCALATE. Settled in round 2, so I raise it only as a nit.

Evidence: plugins/factory/README.md:807
Class: docs review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
