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

## F1. [important] [correctness] `_relanded_by_person()` now also rewrites an earlier person's `Sdlc-Landed: by=person signals=<kinds>` from the current train's entry, and the new entry may hold no reading.

plugins/factory/scripts/landing.py:4935: `_relanded_by_person()` now also rewrites an earlier person's `Sdlc-Landed: by=person signals=<kinds>` from the current train's entry, and the new entry may hold no reading. `landed_signals_field()` then returns `unknown` and the amend replaces a recorded reading with `signals=unknown` plus an 'unrecorded' paragraph. Fix: keep the existing `signals=` when the new entry has no reading (only rewrite when `signal_kinds_read()` gives kinds), or confirm that losing the earlier reading is intended. Failure scenario: The commit line is `Sdlc-Landed: by=person signals=open gate=full`. The change is relanded by a person's train whose `LAND_SHOWN` entry for it has no `kinds` (an older-format entry). The amend produces `signals=unknown` and a 'Landing signals unrecorded' paragraph, and the real reading is lost from history.

Evidence: plugins/factory/scripts/landing.py:4935
Class: code review, round 1
Disposition: intentional
Reason: the intent's Outcome asks for the later landing's `signals=` on the commit, and `unknown` is what that landing read. Keeping the earlier reading would bring back the stale count the change exists to remove. And `write_shown()` always writes `kinds` (line 1165), so an entry without them comes from before 817, which no release has shipped (intent, *Downstream*)
By: code

## F2. [important] [correctness] `asked_refusal()` accepts any change listed in the newest `LAND_SHOWN` batch, however old that record is and even if a train has already used it.

plugins/factory/scripts/train.py:1093: `asked_refusal()` accepts any change listed in the newest `LAND_SHOWN` batch, however old that record is and even if a train has already used it. Nothing deletes or marks the record once a begin takes it (`write_shown()` is the only writer, and no code unlinks it). So the rule that a person's yes covers only the question they last saw can be passed on a reply given to an earlier question. Fix: tie the record to one begin by clearing it or stamping it `taken` when `--begin --by person` succeeds, or compare its `asked` time against the last train's `began`. Failure scenario: The person answers yes to a question about batch [001, 002]. The train begins, 002 is ejected and the train ends. Days later `train --begin 002 --by person` runs with no new `land-check --asking`. `uncovered()` finds 002 in the old batch and the begin goes ahead under `by=person` with no fresh question.

Evidence: plugins/factory/scripts/train.py:1093
Class: code review, round 1
Disposition: intentional
Reason: the intent's Outcome defines the rule as "the last landing question's batch" and asks nothing about age or single use. `--by person` is already refused in an agent's session, so only a person typing the begin by hand reaches this. Making the record one-use is a new rule for a spec to decide, not a defect here
By: code

## F3. [important] [correctness] A person can no longer land at all when the question's record can't be written.

plugins/factory/scripts/train.py:1099: A person can no longer land at all when the question's record can't be written. `land-check --asking` treats a failed `write_shown()` (an OSError on the git common dir) as a warning and the question is still asked. Before this change `--begin --by person` went ahead and only left out changes with checks. Now `asked_refusal()` refuses the whole begin and says 'Ask again (/sdlc-factory:land)', but asking again hits the same failed write, so the person is stuck in a loop. Fix: make a failed record write a refusal at `--asking` time, or have the begin's refusal name the write failure and not 'ask again'. Failure scenario: The git common dir can't be written (permissions, or a full disk). `land-check --asking` warns 'couldn't be recorded' and the person says yes. `train --begin --by person` refuses with 'no landing question is recorded that reads'. Every re-ask repeats this, and the batch never begins.

Evidence: plugins/factory/scripts/train.py:1099
Class: code review, round 1
Disposition: wrong
Reason: `TRAIN_STATE` is in the same git common dir (`train_path()`, train.py:237, `_slot_dir()`), so a begin that can't write the question's record couldn't write its train state either, before this change as after. The claim that the begin used to go ahead doesn't hold, and the intent's Approach 1 names this case and expects asking again to fix a write that failed
By: code

## F4. [nit] [correctness] the added sentence leaves that line well past the file's wrap width, ending `…still begins.

plugins/factory/README.md:51: the added sentence leaves that line well past the file's wrap width, ending `…still begins. The difference is only a way to read the terms: the yes approves`. Rewrap the paragraph.

Evidence: plugins/factory/README.md:51
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F5. [nit] [correctness] the docstring of `asked_about()` breaks its line early at "A record whose batch", leaving a short line.

tests/train_driver.py:48: the docstring of `asked_about()` breaks its line early at "A record whose batch", leaving a short line. Rewrap it.

Evidence: tests/train_driver.py:48
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F6. [nit] [correctness] the inserted sentence leaves the line "about the refusal ...

plugins/factory/README.md:51: the inserted sentence leaves the line "about the refusal ... The difference is only a way to read the terms" over-long and breaks the paragraph's flow, since "The difference" no longer follows the way-direct sentence it refers to. Reflow the text and move the new sentence after the unrelated one

Evidence: plugins/factory/README.md:51
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F7. [nit] [correctness] a misshapen record uses `{"batch": "all"}`, which exercises `batch` being a string.

tests/test_train.py:456: a misshapen record uses `{"batch": "all"}`, which exercises `batch` being a string. Add a case where `batch` is a list of non-strings, since `names_change` would then meet a non-string

Evidence: tests/test_train.py:456
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F8. [important] [context] This is the paragraph that lists what `train --begin` refuses: `--way direct`, and `--by person` or `--by auto` in an agent's session.

docs/REFERENCE.md:642-644: This is the paragraph that lists what `train --begin` refuses: `--way direct`, and `--by person` or `--by auto` in an agent's session. The diff adds a refusal, `--by person` for any change the last recorded landing question didn't ask about, or for every change when no record reads. Nothing in REFERENCE.md, the host-facing contract, says so. The diff's only REFERENCE.md edit is the `signals=` rewrite at about line 3945. Add one sentence after the agent's-session clause: `train --begin --by person` refuses each change the last recorded landing question didn't ask about, or every change when no record reads. It moves nothing, and a part of the batch still begins, as `leave one out` leaves.

Evidence: docs/REFERENCE.md:642-644
Class: docs review, round 1
Disposition: fixed
By: docs

## F9. [important] [context] The new sentence sits between "never an agent's." and "The difference is only a way to read the terms: the yes approves them whole." "The difference" used to follow the sentence about agent sessions.

plugins/factory/README.md:49-52: The new sentence sits between "never an agent's." and "The difference is only a way to read the terms: the yes approves them whole." "The difference" used to follow the sentence about agent sessions. It now follows the new refusal, so the reader can't tell what it refers to. The long line also breaks the file's wrapping. Move the new sentence after "them whole." and wrap it at the file's width.

Evidence: plugins/factory/README.md:49-52
Class: docs review, round 1
Disposition: fixed
By: docs

## F10. [nit] [context] docs {cost S, value low}.

plugins/factory/skills/land/SKILL.md:244: docs {cost S, value low}. "ask again from Step 0" depends on Step 0 being the question step. I didn't check that.

Evidence: plugins/factory/skills/land/SKILL.md:244
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F11. [nit] [correctness] the added text leaves the line "batch still begins, as `leave one out` leaves.

docs/REFERENCE.md:646: the added text leaves the line "batch still begins, as `leave one out` leaves. It never falls back to proposing: an offer gone, another deploy or cleanup, or a fold stops" well past the wrap width. Rewrap the paragraph.

Evidence: docs/REFERENCE.md:646
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F12. [nit] [correctness] the docstring of `asked_about()` still breaks its line early at "A record whose batch", leaving a short line.

tests/train_driver.py:48: the docstring of `asked_about()` still breaks its line early at "A record whose batch", leaving a short line. Rewrap it.

Evidence: tests/train_driver.py:48
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F13. [nit] [contract] the line `batch still begins, as \`leave one out\` leaves.

docs/REFERENCE.md:647: the line `batch still begins, as \`leave one out\` leaves. It never falls back to proposing: …` now runs past the file's wrap width. Reflow the paragraph.

Evidence: docs/REFERENCE.md:647
Class: security review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F14. [nit] [correctness] the line "batch still begins, as `leave one out` leaves.

docs/REFERENCE.md:645: the line "batch still begins, as `leave one out` leaves. It never falls back to proposing: …" is over-long, so the paragraph wraps unevenly. Break it after "leaves."

Evidence: docs/REFERENCE.md:645
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F15. [nit] [correctness] a misshapen record still uses only `{"batch": "all"}`.

tests/test_train.py:491: a misshapen record still uses only `{"batch": "all"}`. Add a case where `batch` is a list of non-strings, such as `[1, null]`, so `names_change` meets a non-string. Raised again from round 1.

Evidence: tests/test_train.py:491
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F16. [nit] [context] docs {cost S, value low}.

plugins/factory/skills/land/SKILL.md:244: docs {cost S, value low}. "ask again from Step 0" points at the wrong step. Step 0 is the mechanical batch, and the recorded question is asked in Step 2 (`land-check --asking`). Suggest "ask again (Step 2)". I checked this round; last round I hadn't.

Evidence: plugins/factory/skills/land/SKILL.md:244
Class: docs review, round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F17. [nit] [context] docs {cost S, value low}.

docs/REFERENCE.md:647: docs {cost S, value low}. The line "It never falls back to proposing: an offer gone, another deploy or cleanup, or a fold stops" runs past the paragraph's wrap width. It is the tail of the sentence the new text was inserted before. Rewrap it.

Evidence: docs/REFERENCE.md:647
Class: docs review, round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
